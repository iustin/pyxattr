PYTHON        = python3
SPHINXOPTS    = -W
SPHINXBUILD   = $(PYTHON) -m sphinx
MYPY          = $(PYTHON) -m mypy
STUBTEST      = $(PYTHON) -m mypy.stubtest
DOCDIR        = doc
DOCHTML       = $(DOCDIR)/html
DOCTREES      = $(DOCDIR)/doctrees
ALLSPHINXOPTS = -d $(DOCTREES) $(SPHINXOPTS) $(DOCDIR)
VERSION       = 0.9.0
FULLVER       = pyxattr-$(VERSION)
DISTFILE      = $(FULLVER).tar.gz

MODNAME = xattr.so
DOCFILES = doc/index.rst doc/module.rst doc/news.md doc/readme.md \
           doc/contributing.md doc/security.md doc/conf.py
PYVERS = 3.9 3.10 3.11 3.12 3.13 3.14 3.15 3.16
REPS = 5

all: doc test

$(MODNAME): xattr.c
	$(PYTHON) ./setup.py build_ext --inplace

$(DOCHTML)/index.html: $(MODNAME) $(DOCFILES) xattr.c
	$(SPHINXBUILD) -b html $(ALLSPHINXOPTS) $(DOCHTML)
	touch $@

doc: $(DOCHTML)/index.html

dist:
	fakeroot $(PYTHON) -m build --sdist --no-isolation

distcheck: dist
	set -e; \
	TDIR=$$(mktemp -d) && \
	trap "rm -rf $$TDIR" EXIT; \
	tar xzf dist/$(DISTFILE) -C $$TDIR && \
	(cd $$TDIR/$(FULLVER) && $(MAKE) doc && $(MAKE) fast-test module-doctests typing-test && $(MAKE) test && $(MAKE) dist) && \
	echo "All good, you can upload $(DISTFILE)!"

test:
	@set -e; \
	for ver in $(PYVERS); do \
	  for flavour in "" "-dbg"; do \
	    if type python$$ver$$flavour >/dev/null; then \
	      echo Testing with python$$ver$$flavour; \
	      python$$ver$$flavour ./setup.py build_ext -i; \
	      python$$ver$$flavour -m pytest tests; \
	    fi; \
	  done; \
	done; \
	for pp in pypy3; do \
	  if type $$pp >/dev/null; then \
	    echo Testing with $$pp; \
	    $$pp ./setup.py build_ext -i; \
	    $$pp -m pytest tests; \
	  fi; \
	done

fast-test:
	$(PYTHON) setup.py build_ext -i
	$(PYTHON) -m pytest tests -v

module-doctests: $(MODNAME)
	$(PYTHON) -c 'import doctest, sys, xattr; sys.exit(doctest.testmod(m=xattr).failed)'

typing-test: $(MODNAME)
	$(PYTHON) -c 'import ast; ast.parse(open("xattr-stubs/__init__.pyi").read(), feature_version=(3, 9))'
	PYTHONPATH=. $(STUBTEST) xattr
	PYTHONPATH=. $(MYPY) --cache-dir=/dev/null --strict --warn-unused-ignores --python-version 3.10 tests/typing_check.py
	PYTHONPATH=. $(MYPY) --cache-dir=/dev/null --strict --warn-unused-ignores tests/typing_check.py

benchmark: $(MODNAME)
	@set -e; \
	TESTFILE=`mktemp`;\
	trap 'rm $$TESTFILE' EXIT; \
	for ver in $(PYVERS) ; do \
	    if type python$$ver >/dev/null; then \
	      echo Benchmarking with python$$ver; \
	      python$$ver ./setup.py build -q; \
	      echo "  - set (with override)"; \
	      python$$ver -m timeit -r $(REPS) -s 'import xattr' "xattr.set('$$TESTFILE', 'user.comment', 'hello')"; \
	      echo "  - list"; \
	      python$$ver -m timeit -r $(REPS) -s 'import xattr' "xattr.list('$$TESTFILE')"; \
	      echo "  - get"; \
	      python$$ver -m timeit -r $(REPS) -s 'import xattr' "xattr.get('$$TESTFILE', 'user.comment')"; \
	      echo "  - set + remove"; \
	      python$$ver -m timeit -r $(REPS) -s 'import xattr' "xattr.set('$$TESTFILE', 'user.comment', 'hello'); xattr.remove('$$TESTFILE', 'user.comment')"; \
	    fi; \
	done;

coverage:
	$(MAKE) clean
	$(MAKE) test CFLAGS="-coverage"
	lcov --capture --directory . --no-external --output-file coverage.info
	genhtml coverage.info --output-directory out

clean:
	rm -rf $(DOCHTML) $(DOCTREES)
	rm -f $(MODNAME)
	rm -f *.so
	rm -rf build pyxattr.egg-info

.PHONY: doc test fast-test module-doctests typing-test benchmark clean dist distcheck coverage
