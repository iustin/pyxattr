/*
 * LD_PRELOAD shim for the test suite: makes [lf]listxattr return a
 * name list whose last name has no terminating NUL, as a misbehaving
 * or malicious filesystem (e.g. a 9p server) could.
 *
 * The list is "user.a", "user.c", optional "user.ppp..." padding
 * names, and finally "user.b" without a NUL (or with one, if
 * $PYXATTR_FAKE_LIST_TERMINATED is set, to test the normal
 * well-formed case at the same lengths). The padding brings the
 * list to the length given in $PYXATTR_FAKE_LIST_LEN (if set), so that
 * the test can make the list exactly fill the caller's buffer. The
 * rest of the caller's buffer is filled with 'X', so that a reader
 * which walks past the returned length sees garbage instead of a
 * lucky zero.
 */
#include <errno.h>
#include <stdlib.h>
#include <string.h>
#include <sys/types.h>

#define MAX_LEN 8192
#define MAX_NAME 200

static char fake_list[MAX_LEN];
static size_t fake_len;

static void build(void) {
    static const char head[] = "user.a\0user.c";  /* plus implicit NUL */
    static const char tail[] = "user.b";
    size_t pos = 0, target = 0, rest, tail_len = strlen(tail);
    const char *env = getenv("PYXATTR_FAKE_LIST_LEN");

    if (fake_len != 0)
        return;
    if (getenv("PYXATTR_FAKE_LIST_TERMINATED") != NULL)
        tail_len += 1;  /* also copy the NUL */
    if (env != NULL)
        target = strtoul(env, NULL, 10);
    memcpy(fake_list, head, sizeof(head));
    pos = sizeof(head);
    /* Each padding name is "user." + at least one 'p' + NUL. */
    if (target > MAX_LEN)
        target = MAX_LEN;
    rest = target > pos + tail_len ? target - pos - tail_len : 0;
    while (rest >= 7) {
        size_t chunk = rest > MAX_NAME ? MAX_NAME : rest;
        if (rest - chunk > 0 && rest - chunk < 7)
            chunk = rest - 7;
        memcpy(fake_list + pos, "user.", 5);
        memset(fake_list + pos + 5, 'p', chunk - 6);
        fake_list[pos + chunk - 1] = '\0';
        pos += chunk;
        rest -= chunk;
    }
    memcpy(fake_list + pos, tail, tail_len);
    fake_len = pos + tail_len;
}

static ssize_t fake(char *list, size_t size) {
    build();
    if (size == 0)
        return fake_len;
    if (size < fake_len) {
        errno = ERANGE;
        return -1;
    }
    memset(list, 'X', size);
    memcpy(list, fake_list, fake_len);
    return fake_len;
}

ssize_t listxattr(const char *path, char *list, size_t size) {
    (void) path;
    return fake(list, size);
}

ssize_t llistxattr(const char *path, char *list, size_t size) {
    (void) path;
    return fake(list, size);
}

ssize_t flistxattr(int fd, char *list, size_t size) {
    (void) fd;
    return fake(list, size);
}
