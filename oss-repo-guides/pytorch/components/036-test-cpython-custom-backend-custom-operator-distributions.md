# Component 036: test / cpython, custom_backend, custom_operator, distributions

> **Pinned snapshot:** [`ec57b6910b07`](https://github.com/pytorch/pytorch/tree/ec57b6910b07c180a33fc6ad614effe5e9772ffd) · **Assigned tracked files:** 231 · **Common types:** `.py` 123, `.diff` 91, `.txt` 9, `.cpp` 4, `[no extension]` 2, `.h` 2

## Responsibility and collaboration

This repository family supports PyTorch development, packaging or platform integration. Its role is defined by file-level hints and callers that include or execute it.

**Exact scope:** `test/cpython/v3_13`, `test/cpython/v3_13/data`, `test/cpython/v3_13/mathdata`, `test/cpython/v3_13/test_unittest`, `test/cpython/v3_13/typinganndata`, `test/custom_backend`, `test/custom_operator`, `test/distributions`. Each path in the ledger is assigned to this guide exactly once.



## Subsystem flow and neighboring code

**C++ test execution flow:** Start with the test target/build definition, then the fixture/helper and test body; follow the assertion back to the C++ API, ATen/c10 behavior or extension being specified. C++ test compilation is itself a contract for headers, linkage, registration and ABI. Distinguish compile-time checks from runtime assertions, and read the paired Python/device test when behavior crosses the language boundary.

**Scope-specific walk:** This group combines CPython fixtures, custom backends/operators and distribution tests. Separate test inputs/expected Python-version behavior from extension implementation; trace registration/schema → custom backend invocation → user API result and cleanup, then pair with relevant C++ extension and operator tests.

Use the exact-scope list and role hints below to map its owned files; confirm call edges in the source because directory co-location alone does not establish a runtime dependency. Neighboring routes: [034](../components/034-test-cpp.md), [035](../components/035-test-cpp-extensions.md), [005](../components/005-aten-src-aten-core-cpu.md), [024](../components/024-c10-direct-files-benchmark-core-cuda-more.md), [092](../components/092-torch-csrc-direct-files-acc-api.md) and the matching phase in [repo traversal Phase 10](../README.md#phase-10). These links connect the scope to the generator/runtime/test boundaries; they are not inferred ownership claims.



**Line anchors to open first:**

- [`test/custom_operator/op.h` — custom_op()](<../../../../OSS/pytorch/test/custom_operator/op.h#L19>) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/test/custom_operator/op.h#L19)
- [`test/cpython/v3_13/test_abc.py` — test_factory](<../../../../OSS/pytorch/test/cpython/v3_13/test_abc.py#L33>) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/test/cpython/v3_13/test_abc.py#L33)

## Traversal method

1. Start with this scope's public headers, entry points, schemas, configuration and README files, identified by their path and role hints below.
2. For each source file, record inputs, owned state, side effects, errors and outward dependencies. For each test, identify setup, oracle, assertion and cleanup. For each fixture, find its consumer.
3. Follow each dependency into its owner component guide. Read the entire file when studying; do not infer full behavior from a filename or a symbol list.
4. Mark a file *deep-read* only after reviewing it in full and following its relevant callers/tests. Hints below are generated from full-file AST/declaration/heading/config scans; they are indexes, not claims that every line has been semantically reviewed.

## File-level coverage ledger

<details>
<summary>Expand the complete file list for this component</summary>

| Tracked file | Role hint from full-file scan |
|---|---|
| [`test/cpython/v3_13/CHANGES.txt`](../../../../OSS/pytorch/test/cpython/v3_13/CHANGES.txt) | Documentation; opening: This subdirectory contains a selection of tests from the CPython repository. Every adapted file pins the same upstream t… |
| [`test/cpython/v3_13/LICENSE`](../../../../OSS/pytorch/test/cpython/v3_13/LICENSE) | extensionless text/data; first record: PYTHON SOFTWARE FOUNDATION LICENSE VERSION 2 |
| [`test/cpython/v3_13/data/README`](../../../../OSS/pytorch/test/cpython/v3_13/data/README) | extensionless text/data; first record: This empty directory serves as destination for temporary files |
| [`test/cpython/v3_13/dataclass_module_1.py`](../../../../OSS/pytorch/test/cpython/v3_13/dataclass_module_1.py) | Python module; top-level: USING_STRINGS, T_CV2, T_CV3, T_IV2, T_IV3, CV, IV |
| [`test/cpython/v3_13/dataclass_module_1_str.py`](../../../../OSS/pytorch/test/cpython/v3_13/dataclass_module_1_str.py) | Python module; top-level: USING_STRINGS, T_CV2, T_CV3, T_IV2, T_IV3, CV, IV |
| [`test/cpython/v3_13/dataclass_module_2.py`](../../../../OSS/pytorch/test/cpython/v3_13/dataclass_module_2.py) | Python module; top-level: USING_STRINGS, T_CV2, T_CV3, T_IV2, T_IV3, CV, IV |
| [`test/cpython/v3_13/dataclass_module_2_str.py`](../../../../OSS/pytorch/test/cpython/v3_13/dataclass_module_2_str.py) | Python module; top-level: USING_STRINGS, T_CV2, T_CV3, T_IV2, T_IV3, CV, IV |
| [`test/cpython/v3_13/dataclass_textanno.py`](../../../../OSS/pytorch/test/cpython/v3_13/dataclass_textanno.py) | Python module; top-level: Foo, Bar |
| [`test/cpython/v3_13/exception_hierarchy.txt`](../../../../OSS/pytorch/test/cpython/v3_13/exception_hierarchy.txt) | Documentation; opening: BaseException ├── BaseExceptionGroup ├── GeneratorExit ├── KeyboardInterrupt ├── SystemExit └── Exception ├── Arithmetic… |
| [`test/cpython/v3_13/list_tests.diff`](../../../../OSS/pytorch/test/cpython/v3_13/list_tests.diff) | .diff text/data; first record: diff --git a/test/cpython/v3_13/list_tests.py b/test/cpython/v3_13/list_tests.py |
| [`test/cpython/v3_13/list_tests.py`](../../../../OSS/pytorch/test/cpython/v3_13/list_tests.py) | Python module; top-level: __TestCase, redirect_imports, RedirectImportFinder, CommonTest |
| [`test/cpython/v3_13/mapping_tests.diff`](../../../../OSS/pytorch/test/cpython/v3_13/mapping_tests.diff) | .diff text/data; first record: diff --git a/test/cpython/v3_13/mapping_tests.py b/test/cpython/v3_13/mapping_tests.py |
| [`test/cpython/v3_13/mapping_tests.py`](../../../../OSS/pytorch/test/cpython/v3_13/mapping_tests.py) | Python module; top-level: __TestCase, redirect_imports, RedirectImportFinder, BasicTestMappingProtocol, TestMappingProtocol, TestHashMappingProtocol |
| [`test/cpython/v3_13/mathdata/cmath_testcases.txt`](../../../../OSS/pytorch/test/cpython/v3_13/mathdata/cmath_testcases.txt) | Documentation; opening: -- Testcases for functions in cmath. -- -- Each line takes the form: -- -- &lt;testid&gt; &lt;function&gt; &lt;input_val… |
| [`test/cpython/v3_13/mathdata/floating_points.txt`](../../../../OSS/pytorch/test/cpython/v3_13/mathdata/floating_points.txt) | Documentation: These numbers are used to test floating point binary-to-decimal conversion.; They are based on the TCL test suite (tests/expr.test), which is based on; test data from:; Brigitte Verdonk, Annie Cu… |
| [`test/cpython/v3_13/mathdata/formatfloat_testcases.txt`](../../../../OSS/pytorch/test/cpython/v3_13/mathdata/formatfloat_testcases.txt) | Documentation; opening: -- 'f' code formatting, with explicit precision (&gt;= 0). Output always -- has the given number of places after the poi… |
| [`test/cpython/v3_13/mathdata/ieee754.txt`](../../../../OSS/pytorch/test/cpython/v3_13/mathdata/ieee754.txt) | Documentation: Python IEEE 754 floating point support; NaNs and INFs; Infinity; Not a Number; opening: ====================================== Python IEEE 754 floating point support =============================… |
| [`test/cpython/v3_13/mathdata/math_testcases.txt`](../../../../OSS/pytorch/test/cpython/v3_13/mathdata/math_testcases.txt) | Documentation; opening: -- Testcases for functions in math. -- -- Each line takes the form: -- -- &lt;testid&gt; &lt;function&gt; &lt;input_valu… |
| [`test/cpython/v3_13/seq_tests.diff`](../../../../OSS/pytorch/test/cpython/v3_13/seq_tests.diff) | .diff text/data; first record: diff --git a/test/cpython/v3_13/seq_tests.py b/test/cpython/v3_13/seq_tests.py |
| [`test/cpython/v3_13/seq_tests.py`](../../../../OSS/pytorch/test/cpython/v3_13/seq_tests.py) | Python module; top-level: __TestCase, redirect_imports, RedirectImportFinder, iterfunc, Sequence, IterFunc, IterGen |
| [`test/cpython/v3_13/string_tests.diff`](../../../../OSS/pytorch/test/cpython/v3_13/string_tests.diff) | .diff text/data; first record: diff --git a/test/cpython/v3_13/string_tests.py b/test/cpython/v3_13/string_tests.py |
| [`test/cpython/v3_13/string_tests.py`](../../../../OSS/pytorch/test/cpython/v3_13/string_tests.py) | Python module; top-level: Sequence, BaseTest, StringLikeTest, MixinStrUnicodeTest |
| [`test/cpython/v3_13/test_abc.diff`](../../../../OSS/pytorch/test/cpython/v3_13/test_abc.diff) | .diff text/data; first record: diff --git a/test/cpython/v3_13/test_abc.py b/test/cpython/v3_13/test_abc.py |
| [`test/cpython/v3_13/test_abc.py`](../../../../OSS/pytorch/test/cpython/v3_13/test_abc.py) | Python module; top-level: test_factory |
| [`test/cpython/v3_13/test_augassign.diff`](../../../../OSS/pytorch/test/cpython/v3_13/test_augassign.diff) | .diff text/data; first record: diff --git a/test/cpython/v3_13/test_augassign.py b/test/cpython/v3_13/test_augassign.py |
| [`test/cpython/v3_13/test_augassign.py`](../../../../OSS/pytorch/test/cpython/v3_13/test_augassign.py) | Python module; top-level: AugAssignTest |
| [`test/cpython/v3_13/test_baseexception.diff`](../../../../OSS/pytorch/test/cpython/v3_13/test_baseexception.diff) | .diff text/data; first record: diff --git a/test/cpython/v3_13/test_baseexception.py b/test/cpython/v3_13/test_baseexception.py |
| [`test/cpython/v3_13/test_baseexception.py`](../../../../OSS/pytorch/test/cpython/v3_13/test_baseexception.py) | Python module; top-level: redirect_imports, RedirectImportFinder, ExceptionClassTests, UsageTests |
| [`test/cpython/v3_13/test_binop.diff`](../../../../OSS/pytorch/test/cpython/v3_13/test_binop.diff) | .diff text/data; first record: diff --git a/test/cpython/v3_13/test_binop.py b/test/cpython/v3_13/test_binop.py |
| [`test/cpython/v3_13/test_binop.py`](../../../../OSS/pytorch/test/cpython/v3_13/test_binop.py) | Python module; top-level: gcd, isint, isnum, isRat, Rat, RatTestCase, OperationLogger |
| [`test/cpython/v3_13/test_bisect.diff`](../../../../OSS/pytorch/test/cpython/v3_13/test_bisect.diff) | .diff text/data; first record: diff --git a/test/cpython/v3_13/test_bisect.py b/test/cpython/v3_13/test_bisect.py |
| [`test/cpython/v3_13/test_bisect.py`](../../../../OSS/pytorch/test/cpython/v3_13/test_bisect.py) | Python module; top-level: py_bisect, c_bisect, Range, _TestBisect, TestBisectPython, TestBisectC, _TestInsort |
| [`test/cpython/v3_13/test_bool.diff`](../../../../OSS/pytorch/test/cpython/v3_13/test_bool.diff) | .diff text/data; first record: diff --git a/test/cpython/v3_13/test_bool.py b/test/cpython/v3_13/test_bool.py |
| [`test/cpython/v3_13/test_bool.py`](../../../../OSS/pytorch/test/cpython/v3_13/test_bool.py) | Python module; top-level: BoolTest |
| [`test/cpython/v3_13/test_builtin.diff`](../../../../OSS/pytorch/test/cpython/v3_13/test_builtin.diff) | .diff text/data; first record: diff --git a/test/cpython/v3_13/test_builtin.py b/test/cpython/v3_13/test_builtin.py |
| [`test/cpython/v3_13/test_builtin.py`](../../../../OSS/pytorch/test/cpython/v3_13/test_builtin.py) | Python source: Squares, __init__, __len__, __getitem__, StrSquares, __init__, __len__, __getitem__ |
| [`test/cpython/v3_13/test_bytes.diff`](../../../../OSS/pytorch/test/cpython/v3_13/test_bytes.diff) | .diff text/data; first record: diff --git a/test/cpython/v3_13/test_bytes.py b/test/cpython/v3_13/test_bytes.py |
| [`test/cpython/v3_13/test_bytes.py`](../../../../OSS/pytorch/test/cpython/v3_13/test_bytes.py) | Python module; top-level: __TestCase, redirect_imports, RedirectImportFinder, Indexable, BaseBytesTest, BytesTest, ByteArrayTest |
| [`test/cpython/v3_13/test_call.diff`](../../../../OSS/pytorch/test/cpython/v3_13/test_call.diff) | .diff text/data; first record: diff --git a/test/cpython/v3_13/test_call.py b/test/cpython/v3_13/test_call.py |
| [`test/cpython/v3_13/test_call.py`](../../../../OSS/pytorch/test/cpython/v3_13/test_call.py) | Python module; top-level: __TestCase, redirect_imports, RedirectImportFinder, BadStr, FunctionCalls, CFunctionCallsErrorMessages, TestCallingConventions |
| [`test/cpython/v3_13/test_class.diff`](../../../../OSS/pytorch/test/cpython/v3_13/test_class.diff) | .diff text/data; first record: diff --git a/test/cpython/v3_13/test_class.py b/test/cpython/v3_13/test_class.py |
| [`test/cpython/v3_13/test_class.py`](../../../../OSS/pytorch/test/cpython/v3_13/test_class.py) | Python module; top-level: testmeths, callLst, trackCall, statictests, method_template, d, AllTests |
| [`test/cpython/v3_13/test_cmath.diff`](../../../../OSS/pytorch/test/cpython/v3_13/test_cmath.diff) | .diff text/data; first record: diff --git a/test/cpython/v3_13/test_cmath.py b/test/cpython/v3_13/test_cmath.py |
| [`test/cpython/v3_13/test_cmath.py`](../../../../OSS/pytorch/test/cpython/v3_13/test_cmath.py) | Python module; top-level: __TestCase, redirect_imports, RedirectImportFinder, INF, NAN, complex_zeros, complex_infinities |
| [`test/cpython/v3_13/test_collections.diff`](../../../../OSS/pytorch/test/cpython/v3_13/test_collections.diff) | .diff text/data; first record: diff --git a/test/cpython/v3_13/test_collections.py b/test/cpython/v3_13/test_collections.py |
| [`test/cpython/v3_13/test_collections.py`](../../../../OSS/pytorch/test/cpython/v3_13/test_collections.py) | Python module; top-level: __TestCase, TestUserObjects, TestChainMap, TestNT, TestNamedTuple, ABCTestCase, _test_gen |
| [`test/cpython/v3_13/test_compare.diff`](../../../../OSS/pytorch/test/cpython/v3_13/test_compare.diff) | .diff text/data; first record: diff --git a/test/cpython/v3_13/test_compare.py b/test/cpython/v3_13/test_compare.py |
| [`test/cpython/v3_13/test_compare.py`](../../../../OSS/pytorch/test/cpython/v3_13/test_compare.py) | Python module; top-level: ComparisonSimpleTest, ComparisonFullTest |
| [`test/cpython/v3_13/test_complex.diff`](../../../../OSS/pytorch/test/cpython/v3_13/test_complex.diff) | .diff text/data; first record: diff --git a/test/cpython/v3_13/test_complex.py b/test/cpython/v3_13/test_complex.py |
| [`test/cpython/v3_13/test_complex.py`](../../../../OSS/pytorch/test/cpython/v3_13/test_complex.py) | Python module; top-level: __TestCase, redirect_imports, RedirectImportFinder, VALID_UNDERSCORE_LITERALS, INVALID_UNDERSCORE_LITERALS, INF, NAN |
| [`test/cpython/v3_13/test_contains.diff`](../../../../OSS/pytorch/test/cpython/v3_13/test_contains.diff) | .diff text/data; first record: diff --git a/test/cpython/v3_13/test_contains.py b/test/cpython/v3_13/test_contains.py |
| [`test/cpython/v3_13/test_contains.py`](../../../../OSS/pytorch/test/cpython/v3_13/test_contains.py) | Python module; top-level: base_set, myset, seq, TestContains |
| [`test/cpython/v3_13/test_contextlib.diff`](../../../../OSS/pytorch/test/cpython/v3_13/test_contextlib.diff) | .diff text/data; first record: diff --git a/test/cpython/v3_13/test_contextlib.py b/test/cpython/v3_13/test_contextlib.py |
| [`test/cpython/v3_13/test_contextlib.py`](../../../../OSS/pytorch/test/cpython/v3_13/test_contextlib.py) | Python module; top-level: __TestCase, redirect_imports, RedirectImportFinder, TestAbstractContextManager, ContextManagerTestCase, ClosingTestCase, NullcontextTestCase |
| [`test/cpython/v3_13/test_copy.diff`](../../../../OSS/pytorch/test/cpython/v3_13/test_copy.diff) | .diff text/data; first record: diff --git a/test/cpython/v3_13/test_copy.py b/test/cpython/v3_13/test_copy.py |
| [`test/cpython/v3_13/test_copy.py`](../../../../OSS/pytorch/test/cpython/v3_13/test_copy.py) | Python module; top-level: __TestCase, redirect_imports, RedirectImportFinder, order_comparisons, equality_comparisons, comparisons, TestCopy |
| [`test/cpython/v3_13/test_dataclasses.diff`](../../../../OSS/pytorch/test/cpython/v3_13/test_dataclasses.diff) | .diff text/data; first record: diff --git a/test/cpython/v3_13/test_dataclasses.py b/test/cpython/v3_13/test_dataclasses.py |
| [`test/cpython/v3_13/test_dataclasses.py`](../../../../OSS/pytorch/test/cpython/v3_13/test_dataclasses.py) | Python source: CustomError, TestCase, test_no_fields, C, test_no_fields_but_member_variable, C, test_one_field_no_default, C |
| [`test/cpython/v3_13/test_decorators.diff`](../../../../OSS/pytorch/test/cpython/v3_13/test_decorators.diff) | .diff text/data; first record: diff --git a/test/cpython/v3_13/test_decorators.py b/test/cpython/v3_13/test_decorators.py |
| [`test/cpython/v3_13/test_decorators.py`](../../../../OSS/pytorch/test/cpython/v3_13/test_decorators.py) | Python module; top-level: funcattrs, MiscDecorators, DbcheckError, dbcheck, countcalls, memoize, TestDecorators |
| [`test/cpython/v3_13/test_defaultdict.diff`](../../../../OSS/pytorch/test/cpython/v3_13/test_defaultdict.diff) | .diff text/data; first record: diff --git a/test/cpython/v3_13/test_defaultdict.py b/test/cpython/v3_13/test_defaultdict.py |
| [`test/cpython/v3_13/test_defaultdict.py`](../../../../OSS/pytorch/test/cpython/v3_13/test_defaultdict.py) | Python module; top-level: __TestCase, redirect_imports, RedirectImportFinder, foobar, TestDefaultDict |
| [`test/cpython/v3_13/test_deque.diff`](../../../../OSS/pytorch/test/cpython/v3_13/test_deque.diff) | .diff text/data; first record: diff --git a/test/cpython/v3_13/test_deque.py b/test/cpython/v3_13/test_deque.py |
| [`test/cpython/v3_13/test_deque.py`](../../../../OSS/pytorch/test/cpython/v3_13/test_deque.py) | Python module; top-level: BIG, fail, BadCmp, MutateCmp, TestBasic, TestVariousIteratorArgs, Deque |
| [`test/cpython/v3_13/test_descr.diff`](../../../../OSS/pytorch/test/cpython/v3_13/test_descr.diff) | .diff text/data; first record: diff --git a/test/cpython/v3_13/test_descr.py b/test/cpython/v3_13/test_descr.py |
| [`test/cpython/v3_13/test_descr.py`](../../../../OSS/pytorch/test/cpython/v3_13/test_descr.py) | Python module; top-level: OperatorsTest, ClassPropertiesAndMethods, DictProxyTests, AAAPTypesLongInitTest, MiscTests, PicklingTests, SharedKeyTests |
| [`test/cpython/v3_13/test_dict.diff`](../../../../OSS/pytorch/test/cpython/v3_13/test_dict.diff) | .diff text/data; first record: diff --git a/test/cpython/v3_13/test_dict.py b/test/cpython/v3_13/test_dict.py |
| [`test/cpython/v3_13/test_dict.py`](../../../../OSS/pytorch/test/cpython/v3_13/test_dict.py) | Python module; top-level: __TestCase, redirect_imports, RedirectImportFinder, DictTest, CAPITest, GeneralMappingTests, Dict |
| [`test/cpython/v3_13/test_dictcomps.diff`](../../../../OSS/pytorch/test/cpython/v3_13/test_dictcomps.diff) | .diff text/data; first record: diff --git a/test/cpython/v3_13/test_dictcomps.py b/test/cpython/v3_13/test_dictcomps.py |
| [`test/cpython/v3_13/test_dictcomps.py`](../../../../OSS/pytorch/test/cpython/v3_13/test_dictcomps.py) | Python module; top-level: g, DictComprehensionTest |
| [`test/cpython/v3_13/test_dictviews.diff`](../../../../OSS/pytorch/test/cpython/v3_13/test_dictviews.diff) | .diff text/data; first record: diff --git a/test/cpython/v3_13/test_dictviews.py b/test/cpython/v3_13/test_dictviews.py |
| [`test/cpython/v3_13/test_dictviews.py`](../../../../OSS/pytorch/test/cpython/v3_13/test_dictviews.py) | Python module; top-level: DictSetTest |
| [`test/cpython/v3_13/test_dynamicclassattribute.diff`](../../../../OSS/pytorch/test/cpython/v3_13/test_dynamicclassattribute.diff) | .diff text/data; first record: diff --git a/test/cpython/v3_13/test_dynamicclassattribute.py b/test/cpython/v3_13/test_dynamicclassattribute.py |
| [`test/cpython/v3_13/test_dynamicclassattribute.py`](../../../../OSS/pytorch/test/cpython/v3_13/test_dynamicclassattribute.py) | Python module; top-level: __TestCase, redirect_imports, RedirectImportFinder, PropertyBase, PropertyGet, PropertySet, PropertyDel |
| [`test/cpython/v3_13/test_enum.diff`](../../../../OSS/pytorch/test/cpython/v3_13/test_enum.diff) | .diff text/data; first record: diff --git a/test/cpython/v3_13/test_enum.py b/test/cpython/v3_13/test_enum.py |
| [`test/cpython/v3_13/test_enum.py`](../../../../OSS/pytorch/test/cpython/v3_13/test_enum.py) | Python module; top-level: __TestCase, python_version, reraise_if_not_enum, MODULE, SHORT_MODULE, test_pickle_dump_load, test_pickle_exception |
| [`test/cpython/v3_13/test_enumerate.diff`](../../../../OSS/pytorch/test/cpython/v3_13/test_enumerate.diff) | .diff text/data; first record: diff --git a/test/cpython/v3_13/test_enumerate.py b/test/cpython/v3_13/test_enumerate.py |
| [`test/cpython/v3_13/test_enumerate.py`](../../../../OSS/pytorch/test/cpython/v3_13/test_enumerate.py) | Python module; top-level: G, I, Ig, X, E, N, PickleTest |
| [`test/cpython/v3_13/test_exception_variations.diff`](../../../../OSS/pytorch/test/cpython/v3_13/test_exception_variations.diff) | .diff text/data; first record: diff --git a/test/cpython/v3_13/test_exception_variations.py b/test/cpython/v3_13/test_exception_variations.py |
| [`test/cpython/v3_13/test_exception_variations.py`](../../../../OSS/pytorch/test/cpython/v3_13/test_exception_variations.py) | Python module; top-level: __TestCase, redirect_imports, RedirectImportFinder, ExceptTestCases |
| [`test/cpython/v3_13/test_exceptions.diff`](../../../../OSS/pytorch/test/cpython/v3_13/test_exceptions.diff) | .diff text/data; first record: diff --git a/test/cpython/v3_13/test_exceptions.py b/test/cpython/v3_13/test_exceptions.py |
| [`test/cpython/v3_13/test_exceptions.py`](../../../../OSS/pytorch/test/cpython/v3_13/test_exceptions.py) | Python module; top-level: __TestCase, redirect_imports, RedirectImportFinder, NaiveException, SlottedNaiveException, BrokenStrException, ExceptionTests |
| [`test/cpython/v3_13/test_float.diff`](../../../../OSS/pytorch/test/cpython/v3_13/test_float.diff) | .diff text/data; first record: diff --git a/test/cpython/v3_13/test_float.py b/test/cpython/v3_13/test_float.py |
| [`test/cpython/v3_13/test_float.py`](../../../../OSS/pytorch/test/cpython/v3_13/test_float.py) | Python module; top-level: __TestCase, redirect_imports, RedirectImportFinder, VALID_UNDERSCORE_LITERALS, INVALID_UNDERSCORE_LITERALS, INF, NAN |
| [`test/cpython/v3_13/test_fnmatch.diff`](../../../../OSS/pytorch/test/cpython/v3_13/test_fnmatch.diff) | .diff text/data; first record: diff --git a/test/cpython/v3_13/test_fnmatch.py b/test/cpython/v3_13/test_fnmatch.py |
| [`test/cpython/v3_13/test_fnmatch.py`](../../../../OSS/pytorch/test/cpython/v3_13/test_fnmatch.py) | Python module; top-level: __TestCase, FnmatchTestCase, TranslateTestCase, FilterTestCase |
| [`test/cpython/v3_13/test_fractions.diff`](../../../../OSS/pytorch/test/cpython/v3_13/test_fractions.diff) | .diff text/data; first record: diff --git a/test/cpython/v3_13/test_fractions.py b/test/cpython/v3_13/test_fractions.py |
| [`test/cpython/v3_13/test_fractions.py`](../../../../OSS/pytorch/test/cpython/v3_13/test_fractions.py) | Python module; top-level: __TestCase, redirect_imports, RedirectImportFinder, F, test_dir, format_testfile, DummyFloat |
| [`test/cpython/v3_13/test_fstring.diff`](../../../../OSS/pytorch/test/cpython/v3_13/test_fstring.diff) | .diff text/data; first record: diff --git a/test/cpython/v3_13/test_fstring.py b/test/cpython/v3_13/test_fstring.py |
| [`test/cpython/v3_13/test_fstring.py`](../../../../OSS/pytorch/test/cpython/v3_13/test_fstring.py) | Python source: RedirectImportFinder, find_spec, TestCase, assertAllRaise, test__format__lookup, X, __format__, test_ast |
| [`test/cpython/v3_13/test_funcattrs.diff`](../../../../OSS/pytorch/test/cpython/v3_13/test_funcattrs.diff) | .diff text/data; first record: diff --git a/test/cpython/v3_13/test_funcattrs.py b/test/cpython/v3_13/test_funcattrs.py |
| [`test/cpython/v3_13/test_funcattrs.py`](../../../../OSS/pytorch/test/cpython/v3_13/test_funcattrs.py) | Python source: global_function, inner_function, LocalClass, inner_global_function, inner_function2, FuncAttrsTest, setUp, F |
| [`test/cpython/v3_13/test_functools.diff`](../../../../OSS/pytorch/test/cpython/v3_13/test_functools.diff) | .diff text/data; first record: diff --git a/test/cpython/v3_13/test_functools.py b/test/cpython/v3_13/test_functools.py |
| [`test/cpython/v3_13/test_functools.py`](../../../../OSS/pytorch/test/cpython/v3_13/test_functools.py) | Python source: replaced_module, capture, signature, MyTuple, BadTuple, __add__, MyDict, _TestPartial |
| [`test/cpython/v3_13/test_generator_stop.diff`](../../../../OSS/pytorch/test/cpython/v3_13/test_generator_stop.diff) | .diff text/data; first record: diff --git a/test/cpython/v3_13/test_generator_stop.py b/test/cpython/v3_13/test_generator_stop.py |
| [`test/cpython/v3_13/test_generator_stop.py`](../../../../OSS/pytorch/test/cpython/v3_13/test_generator_stop.py) | Python module; top-level: __TestCase, redirect_imports, RedirectImportFinder, TestPEP479 |
| [`test/cpython/v3_13/test_generators.diff`](../../../../OSS/pytorch/test/cpython/v3_13/test_generators.diff) | .diff text/data; first record: diff --git a/test/cpython/v3_13/test_generators.py b/test/cpython/v3_13/test_generators.py |
| [`test/cpython/v3_13/test_generators.py`](../../../../OSS/pytorch/test/cpython/v3_13/test_generators.py) | Python module; top-level: __TestCase, redirect_imports, RedirectImportFinder, SignalAndYieldFromTest, FinalizationTest, GeneratorTest, ModifyUnderlyingIterableTest |
| [`test/cpython/v3_13/test_genericclass.diff`](../../../../OSS/pytorch/test/cpython/v3_13/test_genericclass.diff) | .diff text/data; first record: diff --git a/test/cpython/v3_13/test_genericclass.py b/test/cpython/v3_13/test_genericclass.py |
| [`test/cpython/v3_13/test_genericclass.py`](../../../../OSS/pytorch/test/cpython/v3_13/test_genericclass.py) | Python module; top-level: TestMROEntry, TestClassGetitem, CAPITest |
| [`test/cpython/v3_13/test_global.diff`](../../../../OSS/pytorch/test/cpython/v3_13/test_global.diff) | .diff text/data; first record: diff --git a/test/cpython/v3_13/test_global.py b/test/cpython/v3_13/test_global.py |
| [`test/cpython/v3_13/test_global.py`](../../../../OSS/pytorch/test/cpython/v3_13/test_global.py) | Python module; top-level: GlobalTests, setUpModule |
| [`test/cpython/v3_13/test_grammar.diff`](../../../../OSS/pytorch/test/cpython/v3_13/test_grammar.diff) | .diff text/data; first record: diff --git a/test/cpython/v3_13/test_grammar.py b/test/cpython/v3_13/test_grammar.py |
| [`test/cpython/v3_13/test_grammar.py`](../../../../OSS/pytorch/test/cpython/v3_13/test_grammar.py) | Python source: RedirectImportFinder, find_spec, TokenTests, test_backslash, test_plain_integers, test_long_integers, test_floats, test_float_exponent_tokenization |
| [`test/cpython/v3_13/test_graphlib.diff`](../../../../OSS/pytorch/test/cpython/v3_13/test_graphlib.diff) | .diff text/data; first record: diff --git a/test/cpython/v3_13/test_graphlib.py b/test/cpython/v3_13/test_graphlib.py |
| [`test/cpython/v3_13/test_graphlib.py`](../../../../OSS/pytorch/test/cpython/v3_13/test_graphlib.py) | Python module; top-level: __TestCase, TestTopologicalSort |
| [`test/cpython/v3_13/test_hash.diff`](../../../../OSS/pytorch/test/cpython/v3_13/test_hash.diff) | .diff text/data; first record: diff --git a/test/cpython/v3_13/test_hash.py b/test/cpython/v3_13/test_hash.py |
| [`test/cpython/v3_13/test_hash.py`](../../../../OSS/pytorch/test/cpython/v3_13/test_hash.py) | Python module; top-level: IS_64BIT, lcg, pysiphash, skip_unless_internalhash, HashEqualityTestCase, _default_hash, DefaultHash |
| [`test/cpython/v3_13/test_heapq.diff`](../../../../OSS/pytorch/test/cpython/v3_13/test_heapq.diff) | .diff text/data; first record: diff --git a/test/cpython/v3_13/test_heapq.py b/test/cpython/v3_13/test_heapq.py |
| [`test/cpython/v3_13/test_heapq.py`](../../../../OSS/pytorch/test/cpython/v3_13/test_heapq.py) | Python module; top-level: __TestCase, py_heapq, c_heapq, func_names, TestModules, randrange, _TestHeap |
| [`test/cpython/v3_13/test_index.diff`](../../../../OSS/pytorch/test/cpython/v3_13/test_index.diff) | .diff text/data; first record: diff --git a/test/cpython/v3_13/test_index.py b/test/cpython/v3_13/test_index.py |
| [`test/cpython/v3_13/test_index.py`](../../../../OSS/pytorch/test/cpython/v3_13/test_index.py) | Python module; top-level: maxsize, newstyle, TrapInt, BaseTestCase, SeqTestCase, ListTestCase, NewSeq |
| [`test/cpython/v3_13/test_int.diff`](../../../../OSS/pytorch/test/cpython/v3_13/test_int.diff) | .diff text/data; first record: diff --git a/test/cpython/v3_13/test_int.py b/test/cpython/v3_13/test_int.py |
| [`test/cpython/v3_13/test_int.py`](../../../../OSS/pytorch/test/cpython/v3_13/test_int.py) | Python module; top-level: __TestCase, redirect_imports, RedirectImportFinder, VALID_UNDERSCORE_LITERALS, INVALID_UNDERSCORE_LITERALS, L, IntSubclass |
| [`test/cpython/v3_13/test_int_literal.diff`](../../../../OSS/pytorch/test/cpython/v3_13/test_int_literal.diff) | .diff text/data; first record: diff --git a/test/cpython/v3_13/test_int_literal.py b/test/cpython/v3_13/test_int_literal.py |
| [`test/cpython/v3_13/test_int_literal.py`](../../../../OSS/pytorch/test/cpython/v3_13/test_int_literal.py) | Python module; top-level: __TestCase, redirect_imports, RedirectImportFinder, TestHexOctBin |
| [`test/cpython/v3_13/test_isinstance.diff`](../../../../OSS/pytorch/test/cpython/v3_13/test_isinstance.diff) | .diff text/data; first record: diff --git a/test/cpython/v3_13/test_isinstance.py b/test/cpython/v3_13/test_isinstance.py |
| [`test/cpython/v3_13/test_isinstance.py`](../../../../OSS/pytorch/test/cpython/v3_13/test_isinstance.py) | Python module; top-level: __TestCase, TestIsInstanceExceptions, TestIsSubclassExceptions, AbstractClass, AbstractInstance, AbstractSuper, AbstractChild |
| [`test/cpython/v3_13/test_iter.diff`](../../../../OSS/pytorch/test/cpython/v3_13/test_iter.diff) | .diff text/data; first record: diff --git a/test/cpython/v3_13/test_iter.py b/test/cpython/v3_13/test_iter.py |
| [`test/cpython/v3_13/test_iter.py`](../../../../OSS/pytorch/test/cpython/v3_13/test_iter.py) | Python module; top-level: __TestCase, redirect_imports, RedirectImportFinder, TRIPLETS, BasicIterClass, IteratingSequenceClass, IteratorProxyClass |
| [`test/cpython/v3_13/test_iterlen.diff`](../../../../OSS/pytorch/test/cpython/v3_13/test_iterlen.diff) | .diff text/data; first record: diff --git a/test/cpython/v3_13/test_iterlen.py b/test/cpython/v3_13/test_iterlen.py |
| [`test/cpython/v3_13/test_iterlen.py`](../../../../OSS/pytorch/test/cpython/v3_13/test_iterlen.py) | Python module; top-level: n, __TestInvariantWithoutMutations, __TestTemporarilyImmutable, TestRepeat, TestXrange, TestXrangeCustomReversed, TestTuple |
| [`test/cpython/v3_13/test_itertools.diff`](../../../../OSS/pytorch/test/cpython/v3_13/test_itertools.diff) | .diff text/data; first record: diff --git a/test/cpython/v3_13/test_itertools.py b/test/cpython/v3_13/test_itertools.py |
| [`test/cpython/v3_13/test_itertools.py`](../../../../OSS/pytorch/test/cpython/v3_13/test_itertools.py) | Python module; top-level: __TestCase, pickle_deprecated, maxsize, minsize, choice, randrange, lzip |
| [`test/cpython/v3_13/test_keywordonlyarg.diff`](../../../../OSS/pytorch/test/cpython/v3_13/test_keywordonlyarg.diff) | .diff text/data; first record: diff --git a/test/cpython/v3_13/test_keywordonlyarg.py b/test/cpython/v3_13/test_keywordonlyarg.py |
| [`test/cpython/v3_13/test_keywordonlyarg.py`](../../../../OSS/pytorch/test/cpython/v3_13/test_keywordonlyarg.py) | Python module; top-level: __author__, __email__, posonly_sum, keywordonly_sum, keywordonly_nodefaults_sum, keywordonly_and_kwarg_sum, mixedargs_sum |
| [`test/cpython/v3_13/test_list.diff`](../../../../OSS/pytorch/test/cpython/v3_13/test_list.diff) | .diff text/data; first record: diff --git a/test/cpython/v3_13/test_list.py b/test/cpython/v3_13/test_list.py |
| [`test/cpython/v3_13/test_list.py`](../../../../OSS/pytorch/test/cpython/v3_13/test_list.py) | Python module; top-level: __TestCase, redirect_imports, RedirectImportFinder, ListTest |
| [`test/cpython/v3_13/test_listcomps.diff`](../../../../OSS/pytorch/test/cpython/v3_13/test_listcomps.diff) | .diff text/data; first record: diff --git a/test/cpython/v3_13/test_listcomps.py b/test/cpython/v3_13/test_listcomps.py |
| [`test/cpython/v3_13/test_listcomps.py`](../../../../OSS/pytorch/test/cpython/v3_13/test_listcomps.py) | Python module; top-level: doctests, ListComprehensionTest |
| [`test/cpython/v3_13/test_long.diff`](../../../../OSS/pytorch/test/cpython/v3_13/test_long.diff) | .diff text/data; first record: diff --git a/test/cpython/v3_13/test_long.py b/test/cpython/v3_13/test_long.py |
| [`test/cpython/v3_13/test_long.py`](../../../../OSS/pytorch/test/cpython/v3_13/test_long.py) | Python module; top-level: __TestCase, redirect_imports, RedirectImportFinder, SHIFT, BASE, MASK, KARATSUBA_CUTOFF |
| [`test/cpython/v3_13/test_math.diff`](../../../../OSS/pytorch/test/cpython/v3_13/test_math.diff) | .diff text/data; first record: diff --git a/test/cpython/v3_13/test_math.py b/test/cpython/v3_13/test_math.py |
| [`test/cpython/v3_13/test_math.py`](../../../../OSS/pytorch/test/cpython/v3_13/test_math.py) | Python module; top-level: __TestCase, redirect_imports, RedirectImportFinder, eps, NAN, INF, NINF |
| [`test/cpython/v3_13/test_named_expressions.diff`](../../../../OSS/pytorch/test/cpython/v3_13/test_named_expressions.diff) | .diff text/data; first record: diff --git a/test/cpython/v3_13/test_named_expressions.py b/test/cpython/v3_13/test_named_expressions.py |
| [`test/cpython/v3_13/test_named_expressions.py`](../../../../OSS/pytorch/test/cpython/v3_13/test_named_expressions.py) | Python module; top-level: GLOBAL_VAR, NamedExpressionInvalidTest, NamedExpressionAssignmentTest, NamedExpressionScopeTest |
| [`test/cpython/v3_13/test_numeric_tower.diff`](../../../../OSS/pytorch/test/cpython/v3_13/test_numeric_tower.diff) | .diff text/data; first record: diff --git a/test/cpython/v3_13/test_numeric_tower.py b/test/cpython/v3_13/test_numeric_tower.py |
| [`test/cpython/v3_13/test_numeric_tower.py`](../../../../OSS/pytorch/test/cpython/v3_13/test_numeric_tower.py) | Python module; top-level: __TestCase, _PyHASH_MODULUS, _PyHASH_INF, DummyIntegral, HashTest, ComparisonTest |
| [`test/cpython/v3_13/test_operator.diff`](../../../../OSS/pytorch/test/cpython/v3_13/test_operator.diff) | .diff text/data; first record: diff --git a/test/cpython/v3_13/test_operator.py b/test/cpython/v3_13/test_operator.py |
| [`test/cpython/v3_13/test_operator.py`](../../../../OSS/pytorch/test/cpython/v3_13/test_operator.py) | Python module; top-level: __TestCase, py_operator, c_operator, Seq1, Seq2, BadIterable, OperatorTestCase |
| [`test/cpython/v3_13/test_ordered_dict.diff`](../../../../OSS/pytorch/test/cpython/v3_13/test_ordered_dict.diff) | .diff text/data; first record: diff --git a/test/cpython/v3_13/test_ordered_dict.py b/test/cpython/v3_13/test_ordered_dict.py |
| [`test/cpython/v3_13/test_ordered_dict.py`](../../../../OSS/pytorch/test/cpython/v3_13/test_ordered_dict.py) | Python module; top-level: __TestCase, redirect_imports, RedirectImportFinder, py_coll, c_coll, replaced_module, OrderedDictTests |
| [`test/cpython/v3_13/test_patma.diff`](../../../../OSS/pytorch/test/cpython/v3_13/test_patma.diff) | .diff text/data; first record: diff --git a/test/cpython/v3_13/test_patma.py b/test/cpython/v3_13/test_patma.py |
| [`test/cpython/v3_13/test_patma.py`](../../../../OSS/pytorch/test/cpython/v3_13/test_patma.py) | Python module; top-level: Point, TestCompiler, TestInheritance, TestPatma, TestSyntaxErrors, TestTypeErrors, TestValueErrors |
| [`test/cpython/v3_13/test_positional_only_arg.diff`](../../../../OSS/pytorch/test/cpython/v3_13/test_positional_only_arg.diff) | .diff text/data; first record: diff --git a/test/cpython/v3_13/test_positional_only_arg.py b/test/cpython/v3_13/test_positional_only_arg.py |
| [`test/cpython/v3_13/test_positional_only_arg.py`](../../../../OSS/pytorch/test/cpython/v3_13/test_positional_only_arg.py) | Python module; top-level: global_pos_only_f, global_pos_only_and_normal, global_pos_only_defaults, PositionalOnlyTestCase |
| [`test/cpython/v3_13/test_pow.diff`](../../../../OSS/pytorch/test/cpython/v3_13/test_pow.diff) | .diff text/data; first record: diff --git a/test/cpython/v3_13/test_pow.py b/test/cpython/v3_13/test_pow.py |
| [`test/cpython/v3_13/test_pow.py`](../../../../OSS/pytorch/test/cpython/v3_13/test_pow.py) | Python module; top-level: __TestCase, redirect_imports, RedirectImportFinder, PowTest |
| [`test/cpython/v3_13/test_property.diff`](../../../../OSS/pytorch/test/cpython/v3_13/test_property.diff) | .diff text/data; first record: diff --git a/test/cpython/v3_13/test_property.py b/test/cpython/v3_13/test_property.py |
| [`test/cpython/v3_13/test_property.py`](../../../../OSS/pytorch/test/cpython/v3_13/test_property.py) | Python module; top-level: PropertyBase, PropertyGet, PropertySet, PropertyDel, BaseClass, SubClass, PropertyDocBase |
| [`test/cpython/v3_13/test_raise.diff`](../../../../OSS/pytorch/test/cpython/v3_13/test_raise.diff) | .diff text/data; first record: diff --git a/test/cpython/v3_13/test_raise.py b/test/cpython/v3_13/test_raise.py |
| [`test/cpython/v3_13/test_raise.py`](../../../../OSS/pytorch/test/cpython/v3_13/test_raise.py) | Python module; top-level: __TestCase, redirect_imports, RedirectImportFinder, get_tb, Context, TestRaise, TestCause |
| [`test/cpython/v3_13/test_range.diff`](../../../../OSS/pytorch/test/cpython/v3_13/test_range.diff) | .diff text/data; first record: diff --git a/test/cpython/v3_13/test_range.py b/test/cpython/v3_13/test_range.py |
| [`test/cpython/v3_13/test_range.py`](../../../../OSS/pytorch/test/cpython/v3_13/test_range.py) | Python module; top-level: __TestCase, pyrange, pyrange_reversed, RangeTest |
| [`test/cpython/v3_13/test_reprlib.diff`](../../../../OSS/pytorch/test/cpython/v3_13/test_reprlib.diff) | .diff text/data; first record: diff --git a/test/cpython/v3_13/test_reprlib.py b/test/cpython/v3_13/test_reprlib.py |
| [`test/cpython/v3_13/test_reprlib.py`](../../../../OSS/pytorch/test/cpython/v3_13/test_reprlib.py) | Python source: nestedTuple, ReprTests, test_init_kwargs, test_string, test_tuple, test_container, test_set_literal, test_frozenset |
| [`test/cpython/v3_13/test_richcmp.diff`](../../../../OSS/pytorch/test/cpython/v3_13/test_richcmp.diff) | .diff text/data; first record: diff --git a/test/cpython/v3_13/test_richcmp.py b/test/cpython/v3_13/test_richcmp.py |
| [`test/cpython/v3_13/test_richcmp.py`](../../../../OSS/pytorch/test/cpython/v3_13/test_richcmp.py) | Python module; top-level: Number, Vector, opmap, VectorTest, NumberTest, MiscTest, DictTest |
| [`test/cpython/v3_13/test_scope.diff`](../../../../OSS/pytorch/test/cpython/v3_13/test_scope.diff) | .diff text/data; first record: diff --git a/test/cpython/v3_13/test_scope.py b/test/cpython/v3_13/test_scope.py |
| [`test/cpython/v3_13/test_scope.py`](../../../../OSS/pytorch/test/cpython/v3_13/test_scope.py) | Python module; top-level: ScopeTests |
| [`test/cpython/v3_13/test_set.diff`](../../../../OSS/pytorch/test/cpython/v3_13/test_set.diff) | .diff text/data; first record: diff --git a/test/cpython/v3_13/test_set.py b/test/cpython/v3_13/test_set.py |
| [`test/cpython/v3_13/test_set.py`](../../../../OSS/pytorch/test/cpython/v3_13/test_set.py) | Python module; top-level: __TestCase, redirect_imports, RedirectImportFinder, PassThru, check_pass_thru, BadCmp, ReprWrapper |
| [`test/cpython/v3_13/test_slice.diff`](../../../../OSS/pytorch/test/cpython/v3_13/test_slice.diff) | .diff text/data; first record: diff --git a/test/cpython/v3_13/test_slice.py b/test/cpython/v3_13/test_slice.py |
| [`test/cpython/v3_13/test_slice.py`](../../../../OSS/pytorch/test/cpython/v3_13/test_slice.py) | Python module; top-level: evaluate_slice_index, slice_indices, MyIndexable, SliceTest |
| [`test/cpython/v3_13/test_sort.diff`](../../../../OSS/pytorch/test/cpython/v3_13/test_sort.diff) | .diff text/data; first record: diff --git a/test/cpython/v3_13/test_sort.py b/test/cpython/v3_13/test_sort.py |
| [`test/cpython/v3_13/test_sort.py`](../../../../OSS/pytorch/test/cpython/v3_13/test_sort.py) | Python module; top-level: __TestCase, redirect_imports, RedirectImportFinder, verbose, nerrors, check, TestBase |
| [`test/cpython/v3_13/test_str.diff`](../../../../OSS/pytorch/test/cpython/v3_13/test_str.diff) | .diff text/data; first record: diff --git a/test/cpython/v3_13/test_str.py b/test/cpython/v3_13/test_str.py |
| [`test/cpython/v3_13/test_str.py`](../../../../OSS/pytorch/test/cpython/v3_13/test_str.py) | Python module; top-level: __TestCase, redirect_imports, RedirectImportFinder, search_function, duplicate_string, StrSubclass, OtherStrSubclass |
| [`test/cpython/v3_13/test_string.diff`](../../../../OSS/pytorch/test/cpython/v3_13/test_string.diff) | .diff text/data; first record: diff --git a/test/cpython/v3_13/test_string.py b/test/cpython/v3_13/test_string.py |
| [`test/cpython/v3_13/test_string.py`](../../../../OSS/pytorch/test/cpython/v3_13/test_string.py) | Python module; top-level: ModuleTest, Bag, Mapping, TestTemplate |
| [`test/cpython/v3_13/test_subclassinit.diff`](../../../../OSS/pytorch/test/cpython/v3_13/test_subclassinit.diff) | .diff text/data; first record: diff --git a/test/cpython/v3_13/test_subclassinit.py b/test/cpython/v3_13/test_subclassinit.py |
| [`test/cpython/v3_13/test_subclassinit.py`](../../../../OSS/pytorch/test/cpython/v3_13/test_subclassinit.py) | Python module; top-level: Test |
| [`test/cpython/v3_13/test_super.diff`](../../../../OSS/pytorch/test/cpython/v3_13/test_super.diff) | .diff text/data; first record: diff --git a/test/cpython/v3_13/test_super.py b/test/cpython/v3_13/test_super.py |
| [`test/cpython/v3_13/test_super.py`](../../../../OSS/pytorch/test/cpython/v3_13/test_super.py) | Python module; top-level: ADAPTIVE_WARMUP_DELAY, A, B, C, D, E, F |
| [`test/cpython/v3_13/test_sys.diff`](../../../../OSS/pytorch/test/cpython/v3_13/test_sys.diff) | .diff text/data; first record: diff --git a/test/cpython/v3_13/test_sys.py b/test/cpython/v3_13/test_sys.py |
| [`test/cpython/v3_13/test_sys.py`](../../../../OSS/pytorch/test/cpython/v3_13/test_sys.py) | Python module; top-level: __TestCase, redirect_imports, RedirectImportFinder, requires_subinterpreters, DICT_KEY_STRUCT_FORMAT, DisplayHookTest, ActiveExceptionTests |
| [`test/cpython/v3_13/test_tuple.diff`](../../../../OSS/pytorch/test/cpython/v3_13/test_tuple.diff) | .diff text/data; first record: diff --git a/test/cpython/v3_13/test_tuple.py b/test/cpython/v3_13/test_tuple.py |
| [`test/cpython/v3_13/test_tuple.py`](../../../../OSS/pytorch/test/cpython/v3_13/test_tuple.py) | Python module; top-level: __TestCase, redirect_imports, RedirectImportFinder, RUN_ALL_HASH_TESTS, JUST_SHOW_HASH_RESULTS, TupleTest |
| [`test/cpython/v3_13/test_typechecks.diff`](../../../../OSS/pytorch/test/cpython/v3_13/test_typechecks.diff) | .diff text/data; first record: diff --git a/test/cpython/v3_13/test_typechecks.py b/test/cpython/v3_13/test_typechecks.py |
| [`test/cpython/v3_13/test_typechecks.py`](../../../../OSS/pytorch/test/cpython/v3_13/test_typechecks.py) | Python module; top-level: ABC, Integer, SubInt, TypeChecksTest |
| [`test/cpython/v3_13/test_types.diff`](../../../../OSS/pytorch/test/cpython/v3_13/test_types.diff) | .diff text/data; first record: diff --git a/test/cpython/v3_13/test_types.py b/test/cpython/v3_13/test_types.py |
| [`test/cpython/v3_13/test_types.py`](../../../../OSS/pytorch/test/cpython/v3_13/test_types.py) | Python module; top-level: no_rerun, T, Example, Forward, clear_typing_caches, TypesTests, UnionTests |
| [`test/cpython/v3_13/test_unary.diff`](../../../../OSS/pytorch/test/cpython/v3_13/test_unary.diff) | .diff text/data; first record: diff --git a/test/cpython/v3_13/test_unary.py b/test/cpython/v3_13/test_unary.py |
| [`test/cpython/v3_13/test_unary.py`](../../../../OSS/pytorch/test/cpython/v3_13/test_unary.py) | Python module; top-level: UnaryOpTestCase |
| [`test/cpython/v3_13/test_unittest/test_assertions.diff`](../../../../OSS/pytorch/test/cpython/v3_13/test_unittest/test_assertions.diff) | .diff text/data; first record: diff --git a/test/cpython/v3_13/test_unittest/test_assertions.py b/test/cpython/v3_13/test_unittest/test_assertions.py |
| [`test/cpython/v3_13/test_unittest/test_assertions.py`](../../../../OSS/pytorch/test/cpython/v3_13/test_unittest/test_assertions.py) | Python module; top-level: __TestCase, redirect_imports, RedirectImportFinder, Test_Assertions, TestLongMessage |
| [`test/cpython/v3_13/test_userdict.diff`](../../../../OSS/pytorch/test/cpython/v3_13/test_userdict.diff) | .diff text/data; first record: diff --git a/test/cpython/v3_13/test_userdict.py b/test/cpython/v3_13/test_userdict.py |
| [`test/cpython/v3_13/test_userdict.py`](../../../../OSS/pytorch/test/cpython/v3_13/test_userdict.py) | Python module; top-level: __TestCase, redirect_imports, RedirectImportFinder, d0, d1, d2, d3 |
| [`test/cpython/v3_13/test_userlist.diff`](../../../../OSS/pytorch/test/cpython/v3_13/test_userlist.diff) | .diff text/data; first record: diff --git a/test/cpython/v3_13/test_userlist.py b/test/cpython/v3_13/test_userlist.py |
| [`test/cpython/v3_13/test_userlist.py`](../../../../OSS/pytorch/test/cpython/v3_13/test_userlist.py) | Python module; top-level: __TestCase, redirect_imports, RedirectImportFinder, UserListTest |
| [`test/cpython/v3_13/test_userstring.diff`](../../../../OSS/pytorch/test/cpython/v3_13/test_userstring.diff) | .diff text/data; first record: diff --git a/test/cpython/v3_13/test_userstring.py b/test/cpython/v3_13/test_userstring.py |
| [`test/cpython/v3_13/test_userstring.py`](../../../../OSS/pytorch/test/cpython/v3_13/test_userstring.py) | Python module; top-level: UserStringTest |
| [`test/cpython/v3_13/test_with.diff`](../../../../OSS/pytorch/test/cpython/v3_13/test_with.diff) | .diff text/data; first record: diff --git a/test/cpython/v3_13/test_with.py b/test/cpython/v3_13/test_with.py |
| [`test/cpython/v3_13/test_with.py`](../../../../OSS/pytorch/test/cpython/v3_13/test_with.py) | Python module; top-level: __TestCase, __author__, __email__, MockContextManager, mock_contextmanager, MockResource, mock_contextmanager_generator |
| [`test/cpython/v3_13/test_yield_from.diff`](../../../../OSS/pytorch/test/cpython/v3_13/test_yield_from.diff) | .diff text/data; first record: diff --git a/test/cpython/v3_13/test_yield_from.py b/test/cpython/v3_13/test_yield_from.py |
| [`test/cpython/v3_13/test_yield_from.py`](../../../../OSS/pytorch/test/cpython/v3_13/test_yield_from.py) | Python module; top-level: __TestCase, redirect_imports, RedirectImportFinder, TestPEP380Operation, TestInterestingEdgeCases |
| [`test/cpython/v3_13/typinganndata/__init__.py`](../../../../OSS/pytorch/test/cpython/v3_13/typinganndata/__init__.py) | Python module |
| [`test/cpython/v3_13/typinganndata/_typed_dict_helper.py`](../../../../OSS/pytorch/test/cpython/v3_13/typinganndata/_typed_dict_helper.py) | Python module; top-level: OptionalIntType, Foo, T, FooGeneric, VeryAnnotated; Used to test `get_type_hints()` on a cross-module inherited `TypedDict` class This script uses future annotations to postpone a type… |
| [`test/cpython/v3_13/typinganndata/ann_module.py`](../../../../OSS/pytorch/test/cpython/v3_13/typinganndata/ann_module.py) | Python module; top-level: C, x, y, f, M, pars, D; The module for testing variable annotations. |
| [`test/cpython/v3_13/typinganndata/ann_module2.py`](../../../../OSS/pytorch/test/cpython/v3_13/typinganndata/ann_module2.py) | Python module; top-level: i, j, x, f, C, c, __annotations__; Some correct syntax for variable annotation here. |
| [`test/cpython/v3_13/typinganndata/ann_module3.py`](../../../../OSS/pytorch/test/cpython/v3_13/typinganndata/ann_module3.py) | Python module; top-level: f_bad_ann, C_OK, D_bad_ann, g_bad_ann; Correct syntax for variable annotation that should fail at runtime in a certain manner. |
| [`test/cpython/v3_13/typinganndata/ann_module4.py`](../../../../OSS/pytorch/test/cpython/v3_13/typinganndata/ann_module4.py) | Python module; top-level: a, b |
| [`test/cpython/v3_13/typinganndata/ann_module5.py`](../../../../OSS/pytorch/test/cpython/v3_13/typinganndata/ann_module5.py) | Python module; top-level: name, MyClass |
| [`test/cpython/v3_13/typinganndata/ann_module6.py`](../../../../OSS/pytorch/test/cpython/v3_13/typinganndata/ann_module6.py) | Python module; top-level: wrong |
| [`test/cpython/v3_13/typinganndata/ann_module695.py`](../../../../OSS/pytorch/test/cpython/v3_13/typinganndata/ann_module695.py) | Python source: A, B, generic_function |
| [`test/cpython/v3_13/typinganndata/ann_module7.py`](../../../../OSS/pytorch/test/cpython/v3_13/typinganndata/ann_module7.py) | Python module; top-level: DEFAULT_BUFFER_SIZE, BufferedReader |
| [`test/cpython/v3_13/typinganndata/ann_module8.py`](../../../../OSS/pytorch/test/cpython/v3_13/typinganndata/ann_module8.py) | Python module; top-level: NoTypeCheck_Outer, NoTypeCheck_function |
| [`test/cpython/v3_13/typinganndata/ann_module9.py`](../../../../OSS/pytorch/test/cpython/v3_13/typinganndata/ann_module9.py) | Python module; top-level: ann, A, ann1 |
| [`test/cpython/v3_13/typinganndata/mod_generics_cache.py`](../../../../OSS/pytorch/test/cpython/v3_13/typinganndata/mod_generics_cache.py) | Python source: A, B, A |
| [`test/custom_backend/CMakeLists.txt`](../../../../OSS/pytorch/test/custom_backend/CMakeLists.txt) | Documentation: Basic CMake setup; CI reuses these build artifacts across runners that may have different; absolute workspace paths; emit $ORIGIN-relative RUNPATH so the binary finds; its sibling .so wherever th… |
| [`test/custom_backend/backend.py`](../../../../OSS/pytorch/test/custom_backend/backend.py) | Python module; top-level: get_custom_backend_library_path, to_custom_backend, Model, main |
| [`test/custom_backend/custom_backend.cpp`](../../../../OSS/pytorch/test/custom_backend/custom_backend.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/custom_backend/custom_backend.h`](../../../../OSS/pytorch/test/custom_backend/custom_backend.h) | C/C++ source/header; notable declarations: CustomBackend |
| [`test/custom_backend/test_custom_backend.cpp`](../../../../OSS/pytorch/test/custom_backend/test_custom_backend.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/custom_backend/test_custom_backend.py`](../../../../OSS/pytorch/test/custom_backend/test_custom_backend.py) | Python module; top-level: TestCustomBackend |
| [`test/custom_operator/CMakeLists.txt`](../../../../OSS/pytorch/test/custom_operator/CMakeLists.txt) | Documentation: Basic CMake setup; CI reuses these build artifacts across runners that may have different; absolute workspace paths; emit $ORIGIN-relative RUNPATH so the binary finds; its sibling .so wherever th… |
| [`test/custom_operator/model.py`](../../../../OSS/pytorch/test/custom_operator/model.py) | Python module; top-level: get_custom_op_library_path, Model, main |
| [`test/custom_operator/my_custom_ops.py`](../../../../OSS/pytorch/test/custom_operator/my_custom_ops.py) | Python module; top-level: nonzero_abstract |
| [`test/custom_operator/my_custom_ops2.py`](../../../../OSS/pytorch/test/custom_operator/my_custom_ops2.py) | Python module; top-level: sin_abstract |
| [`test/custom_operator/op.cpp`](../../../../OSS/pytorch/test/custom_operator/op.cpp) | C/C++ source/header; notable declarations: CustomOpAutogradFunction, custom |
| [`test/custom_operator/op.h`](../../../../OSS/pytorch/test/custom_operator/op.h) | C/C++ source/header; follow included declarations and callers |
| [`test/custom_operator/pointwise.py`](../../../../OSS/pytorch/test/custom_operator/pointwise.py) | Python module; top-level: cos_abstract, tan_abstract |
| [`test/custom_operator/test_custom_ops.cpp`](../../../../OSS/pytorch/test/custom_operator/test_custom_ops.cpp) | C/C++ source/header; follow included declarations and callers |
| [`test/custom_operator/test_custom_ops.py`](../../../../OSS/pytorch/test/custom_operator/test_custom_ops.py) | Python module; top-level: TestCustomOperators |
| [`test/custom_operator/test_infer_schema_annotation.py`](../../../../OSS/pytorch/test/custom_operator/test_infer_schema_annotation.py) | Python module; top-level: mutates_args, TestInferSchemaWithAnnotation |
| [`test/custom_operator/test_inplace_tag.py`](../../../../OSS/pytorch/test/custom_operator/test_inplace_tag.py) | Python module; top-level: _test_lib, _add_inplace_impl, TestInplaceTag |
| [`test/custom_operator/test_out_variant.py`](../../../../OSS/pytorch/test/custom_operator/test_out_variant.py) | Python module; top-level: _test_lib, _add_out_impl, _add_mul_out_impl, TestOutVariant |
| [`test/distributions/test_constraints.py`](../../../../OSS/pytorch/test/distributions/test_constraints.py) | Python module; top-level: EXAMPLES, CONSTRAINTS, build_constraint, TestConstraintsDevice |
| [`test/distributions/test_distributions.py`](../../../../OSS/pytorch/test/distributions/test_distributions.py) | Python module; top-level: load_tests, TEST_NUMPY, pairwise, is_all_nan, Example, _get_examples, _get_bad_examples; Note [Randomized statistical tests] ----------------------------------- This note describes how… |
| [`test/distributions/test_transforms.py`](../../../../OSS/pytorch/test/distributions/test_transforms.py) | Python module; top-level: get_transforms, reshape_transform, transform_id, generate_data, TRANSFORMS_CACHE_ACTIVE, TRANSFORMS_CACHE_INACTIVE, ALL_TRANSFORMS |
| [`test/distributions/test_utils.py`](../../../../OSS/pytorch/test/distributions/test_utils.py) | Python module; top-level: TestTrilMatrixToVec |

</details>
