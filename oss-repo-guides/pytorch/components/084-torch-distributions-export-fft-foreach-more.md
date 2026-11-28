# Component 084: torch / distributions, export, fft, foreach, more

> **Pinned snapshot:** [`ec57b6910b07`](https://github.com/pytorch/pytorch/tree/ec57b6910b07c180a33fc6ad614effe5e9772ffd) · **Assigned tracked files:** 296 · **Common types:** `.py` 215, `.h` 62, `.md` 5, `.txt` 4, `.bzl` 3, `.cpp` 3, `.in` 2, `.oss` 1

## Responsibility and collaboration

This repository family supports PyTorch development, packaging or platform integration. Its role is defined by file-level hints and callers that include or execute it.

**Exact scope:** `torch/distributions`, `torch/export`, `torch/export/experimental`, `torch/export/passes`, `torch/export/pt2_archive`, `torch/fft`, `torch/foreach`, `torch/func`, `torch/futures`, `torch/fx`, `torch/fx/experimental`, `torch/fx/experimental/migrate_gradual_types`, `torch/fx/experimental/unification`, `torch/fx/experimental/unification/multipledispatch`, `torch/fx/passes`, `torch/fx/passes/backends`; further path groups are listed below. Each path in the ledger is assigned to this guide exactly once.



## Subsystem flow and neighboring code

**Python frontend and subsystem flow:** Begin with the exported Python API or package initializer, then follow imports into the subsystem implementation and down to ATen/c10 or `torch._C` only where the behavior crosses native boundaries. Track state ownership, validation/errors, serialization and compatibility separately from compute. Read subsystem tests and public docs alongside implementation; module-local helpers are not automatically public API.

**Scope-specific walk:** This group covers distributions, export, FFT, foreach, FX and adjacent APIs. For each API, track public validation and tensor shape/dtype contract into composite/native operators; for FX/export follow graph metadata and serialization separately. Tests should cover numerical edge cases and compile/eager agreement.

Use the exact-scope list and role hints below to map its owned files; confirm call edges in the source because directory co-location alone does not establish a runtime dependency. Neighboring routes: [080](../components/080-torch-export-functorch-higher-order-ops-lazy-more.md), [081](../components/081-torch-numpy-prims-prims-common-refs-more.md), [082](../components/082-torch-ao-autograd-backends-compiler-more.md), [083](../components/083-torch-direct-files-c-c-flatbuffer-awaits-more.md), [085](../components/085-torch-masked-monitor-mps-mtia-more.md), [086](../components/086-torch-onnx-optim-package-profiler-more.md), [087](../components/087-torch-testing-utils.md), [088](../components/088-torch-xpu.md), [091](../components/091-torch-csrc-autograd-cpu-cuda-dynamo-more.md), [092](../components/092-torch-csrc-direct-files-acc-api.md), [034](../components/034-test-cpp.md), [037](../components/037-test-direct-files-ao-autograd-backends-more.md) and the matching phase in [repo traversal Phase 6](../README.md#phase-6). These links connect the scope to the generator/runtime/test boundaries; they are not inferred ownership claims.



**Line anchors to open first:**

- [`torch/fx/node.py` — _device_annotation](<../../../../OSS/pytorch/torch/fx/node.py#L126>) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/fx/node.py#L126)
- [`torch/fx/passes/tests/test_pass_manager.py` — class TestPassManager](<../../../../OSS/pytorch/torch/fx/passes/tests/test_pass_manager.py#L11>) · [pinned upstream](https://github.com/pytorch/pytorch/blob/ec57b6910b07c180a33fc6ad614effe5e9772ffd/torch/fx/passes/tests/test_pass_manager.py#L11)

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
| [`torch/distributions/__init__.py`](../../../../OSS/pytorch/torch/distributions/__init__.py) | Python module; top-level: __all__; The ``distributions`` package contains parameterizable probability distributions and sampling functions. |
| [`torch/distributions/bernoulli.py`](../../../../OSS/pytorch/torch/distributions/bernoulli.py) | Python module; top-level: __all__, Bernoulli |
| [`torch/distributions/beta.py`](../../../../OSS/pytorch/torch/distributions/beta.py) | Python module; top-level: __all__, Beta |
| [`torch/distributions/binomial.py`](../../../../OSS/pytorch/torch/distributions/binomial.py) | Python module; top-level: __all__, _clamp_by_zero, Binomial |
| [`torch/distributions/categorical.py`](../../../../OSS/pytorch/torch/distributions/categorical.py) | Python module; top-level: __all__, Categorical |
| [`torch/distributions/cauchy.py`](../../../../OSS/pytorch/torch/distributions/cauchy.py) | Python module; top-level: __all__, Cauchy |
| [`torch/distributions/chi2.py`](../../../../OSS/pytorch/torch/distributions/chi2.py) | Python module; top-level: __all__, Chi2 |
| [`torch/distributions/constraint_registry.py`](../../../../OSS/pytorch/torch/distributions/constraint_registry.py) | Python module; top-level: __all__, ConstraintRegistry, biject_to, transform_to, _transform_to_real, _biject_to_independent, _transform_to_independent; PyTorch provides two global :class:`ConstraintRegistry` obj… |
| [`torch/distributions/constraints.py`](../../../../OSS/pytorch/torch/distributions/constraints.py) | Python module; top-level: __all__, Constraint, _Dependent, is_dependent, _DependentProperty, _IndependentConstraint, MixtureSameFamilyConstraint |
| [`torch/distributions/continuous_bernoulli.py`](../../../../OSS/pytorch/torch/distributions/continuous_bernoulli.py) | Python module; top-level: __all__, ContinuousBernoulli |
| [`torch/distributions/dirichlet.py`](../../../../OSS/pytorch/torch/distributions/dirichlet.py) | Python module; top-level: __all__, _Dirichlet_backward, _Dirichlet, Dirichlet |
| [`torch/distributions/distribution.py`](../../../../OSS/pytorch/torch/distributions/distribution.py) | Python module; top-level: __all__, _all_true_or_runtime_assert, Distribution |
| [`torch/distributions/exp_family.py`](../../../../OSS/pytorch/torch/distributions/exp_family.py) | Python module; top-level: __all__, ExponentialFamily |
| [`torch/distributions/exponential.py`](../../../../OSS/pytorch/torch/distributions/exponential.py) | Python module; top-level: __all__, Exponential |
| [`torch/distributions/fishersnedecor.py`](../../../../OSS/pytorch/torch/distributions/fishersnedecor.py) | Python module; top-level: __all__, FisherSnedecor |
| [`torch/distributions/gamma.py`](../../../../OSS/pytorch/torch/distributions/gamma.py) | Python module; top-level: __all__, _standard_gamma, Gamma |
| [`torch/distributions/generalized_pareto.py`](../../../../OSS/pytorch/torch/distributions/generalized_pareto.py) | Python module; top-level: __all__, GeneralizedPareto |
| [`torch/distributions/geometric.py`](../../../../OSS/pytorch/torch/distributions/geometric.py) | Python module; top-level: __all__, Geometric |
| [`torch/distributions/gumbel.py`](../../../../OSS/pytorch/torch/distributions/gumbel.py) | Python module; top-level: __all__, Gumbel |
| [`torch/distributions/half_cauchy.py`](../../../../OSS/pytorch/torch/distributions/half_cauchy.py) | Python module; top-level: __all__, HalfCauchy |
| [`torch/distributions/half_normal.py`](../../../../OSS/pytorch/torch/distributions/half_normal.py) | Python module; top-level: __all__, HalfNormal |
| [`torch/distributions/independent.py`](../../../../OSS/pytorch/torch/distributions/independent.py) | Python module; top-level: __all__, D, Independent |
| [`torch/distributions/inverse_gamma.py`](../../../../OSS/pytorch/torch/distributions/inverse_gamma.py) | Python module; top-level: __all__, InverseGamma |
| [`torch/distributions/kl.py`](../../../../OSS/pytorch/torch/distributions/kl.py) | Python module; top-level: _KL_REGISTRY, _KL_MEMOIZE, __all__, register_kl, _Match, _dispatch_kl, _infinite_like |
| [`torch/distributions/kumaraswamy.py`](../../../../OSS/pytorch/torch/distributions/kumaraswamy.py) | Python module; top-level: __all__, _moments, Kumaraswamy |
| [`torch/distributions/laplace.py`](../../../../OSS/pytorch/torch/distributions/laplace.py) | Python module; top-level: __all__, Laplace |
| [`torch/distributions/lkj_cholesky.py`](../../../../OSS/pytorch/torch/distributions/lkj_cholesky.py) | Python module; top-level: __all__, LKJCholesky; This closely follows the implementation in NumPyro (https://github.com/pyro-ppl/numpyro). |
| [`torch/distributions/log_normal.py`](../../../../OSS/pytorch/torch/distributions/log_normal.py) | Python module; top-level: __all__, LogNormal |
| [`torch/distributions/logistic_normal.py`](../../../../OSS/pytorch/torch/distributions/logistic_normal.py) | Python module; top-level: __all__, LogisticNormal |
| [`torch/distributions/lowrank_multivariate_normal.py`](../../../../OSS/pytorch/torch/distributions/lowrank_multivariate_normal.py) | Python module; top-level: __all__, _batch_capacitance_tril, _batch_lowrank_logdet, _batch_lowrank_mahalanobis, LowRankMultivariateNormal |
| [`torch/distributions/mixture_same_family.py`](../../../../OSS/pytorch/torch/distributions/mixture_same_family.py) | Python module; top-level: __all__, MixtureSameFamily |
| [`torch/distributions/multinomial.py`](../../../../OSS/pytorch/torch/distributions/multinomial.py) | Python module; top-level: __all__, Multinomial |
| [`torch/distributions/multivariate_normal.py`](../../../../OSS/pytorch/torch/distributions/multivariate_normal.py) | Python module; top-level: __all__, _batch_mv, _batch_mahalanobis, _precision_to_scale_tril, MultivariateNormal |
| [`torch/distributions/negative_binomial.py`](../../../../OSS/pytorch/torch/distributions/negative_binomial.py) | Python module; top-level: __all__, NegativeBinomial |
| [`torch/distributions/normal.py`](../../../../OSS/pytorch/torch/distributions/normal.py) | Python module; top-level: __all__, Normal |
| [`torch/distributions/one_hot_categorical.py`](../../../../OSS/pytorch/torch/distributions/one_hot_categorical.py) | Python module; top-level: __all__, OneHotCategorical, OneHotCategoricalStraightThrough |
| [`torch/distributions/pareto.py`](../../../../OSS/pytorch/torch/distributions/pareto.py) | Python module; top-level: __all__, Pareto |
| [`torch/distributions/poisson.py`](../../../../OSS/pytorch/torch/distributions/poisson.py) | Python module; top-level: __all__, Poisson |
| [`torch/distributions/relaxed_bernoulli.py`](../../../../OSS/pytorch/torch/distributions/relaxed_bernoulli.py) | Python module; top-level: __all__, LogitRelaxedBernoulli, RelaxedBernoulli |
| [`torch/distributions/relaxed_categorical.py`](../../../../OSS/pytorch/torch/distributions/relaxed_categorical.py) | Python module; top-level: __all__, ExpRelaxedCategorical, RelaxedOneHotCategorical |
| [`torch/distributions/studentT.py`](../../../../OSS/pytorch/torch/distributions/studentT.py) | Python module; top-level: __all__, StudentT |
| [`torch/distributions/transformed_distribution.py`](../../../../OSS/pytorch/torch/distributions/transformed_distribution.py) | Python module; top-level: __all__, TransformedDistribution |
| [`torch/distributions/transforms.py`](../../../../OSS/pytorch/torch/distributions/transforms.py) | Python module; top-level: __all__, Transform, _InverseTransform, ComposeTransform, identity_transform, IndependentTransform, ReshapeTransform |
| [`torch/distributions/uniform.py`](../../../../OSS/pytorch/torch/distributions/uniform.py) | Python module; top-level: __all__, Uniform |
| [`torch/distributions/utils.py`](../../../../OSS/pytorch/torch/distributions/utils.py) | Python module; top-level: euler_constant, __all__, broadcast_all, _standard_normal, _sum_rightmost, logits_to_probs, clamp_probs |
| [`torch/distributions/von_mises.py`](../../../../OSS/pytorch/torch/distributions/von_mises.py) | Python module; top-level: __all__, _eval_poly, _I0_COEF_SMALL, _I0_COEF_LARGE, _I1_COEF_SMALL, _I1_COEF_LARGE, _COEF_SMALL |
| [`torch/distributions/weibull.py`](../../../../OSS/pytorch/torch/distributions/weibull.py) | Python module; top-level: __all__, Weibull |
| [`torch/distributions/wishart.py`](../../../../OSS/pytorch/torch/distributions/wishart.py) | Python module; top-level: __all__, _log_2, _mvdigamma, _clamp_above_eps, Wishart |
| [`torch/export/__init__.py`](../../../../OSS/pytorch/torch/export/__init__.py) | Python module; top-level: __all__, PassType, log, export, DEFAULT_PICKLE_PROTOCOL, save, load |
| [`torch/export/_draft_export.py`](../../../../OSS/pytorch/torch/export/_draft_export.py) | Python module; top-level: log, _DRAFT_EXPORT_WARNING_COLOR, _DRAFT_EXPORT_SUCCESS_COLOR, _DRAFT_EXPORT_END_COLOR, _format_colored, FailureType, prettify_stack |
| [`torch/export/_leakage_detection_utils.py`](../../../../OSS/pytorch/torch/export/_leakage_detection_utils.py) | Python module; top-level: _SKIP_TYPES, _is_globals_or_locals, _is_tracked_fake, _is_gm_meta_like_dict, _dict_is_attr_of_tracked_fake, find_legit_leaks_from_referrers |
| [`torch/export/_patches.py`](../../../../OSS/pytorch/torch/export/_patches.py) | Python module; top-level: _clone_tensors_that_alias, one_layer_while_loop_lstm, lstm_while_loop_impl, one_layer_while_loop_gru, gru_while_loop_impl, _register_rnn_while_loop_decomposition, register_lstm_while_l… |
| [`torch/export/_remove_auto_functionalized_pass.py`](../../../../OSS/pytorch/torch/export/_remove_auto_functionalized_pass.py) | Python module; top-level: remove_self_clone, unsafe_remove_auto_functionalized_pass |
| [`torch/export/_remove_effect_tokens_pass.py`](../../../../OSS/pytorch/torch/export/_remove_effect_tokens_pass.py) | Python module; top-level: _get_custom_obj_for_node, _replace_with_effects_node, _replace_invoke_subgraph_node, _remove_effect_tokens |
| [`torch/export/_safeguard.py`](../../../../OSS/pytorch/torch/export/_safeguard.py) | Python module; top-level: AutogradStateOpsFailSafeguard |
| [`torch/export/_state_dict_utils.py`](../../../../OSS/pytorch/torch/export/_state_dict_utils.py) | Python module; top-level: _get_underlying_module, _clear_traced_params_buffers, _restore_state_dict; State dict utilities for torch.export. |
| [`torch/export/_swap.py`](../../../../OSS/pytorch/torch/export/_swap.py) | Python module; top-level: log, _get_getitem_users, _try_remove_connecting_pytrees, _remove_extraneous_pytrees, _construct_inputs, _insert_call_module, _deconstruct_outputs |
| [`torch/export/_trace.py`](../../../../OSS/pytorch/torch/export/_trace.py) | Python module; top-level: log, _DimDynamicShapesSpec, _DynamicShapesInput, ExportDynamoConfig, ATenExportArtifact, ExportArtifact, DEFAULT_EXPORT_DYNAMO_CONFIG |
| [`torch/export/_tree_utils.py`](../../../../OSS/pytorch/torch/export/_tree_utils.py) | Python module; top-level: reorder_kwargs, is_equivalent |
| [`torch/export/_unlift.py`](../../../../OSS/pytorch/torch/export/_unlift.py) | Python module; top-level: eq_spec, _check_inputs_match, _force_ep_signature_match, _force_gm_signature_match, _convert_guards_code_to_fn, _check_input_constraints_for_module, _check_input_constraints_pre_hook |
| [`torch/export/_wrapper_utils.py`](../../../../OSS/pytorch/torch/export/_wrapper_utils.py) | Python module; top-level: _WrapperModule |
| [`torch/export/custom_obj.py`](../../../../OSS/pytorch/torch/export/custom_obj.py) | Python module; top-level: __all__, ScriptObjectMeta |
| [`torch/export/custom_ops.py`](../../../../OSS/pytorch/torch/export/custom_ops.py) | Python module; top-level: lib, _access_subclass_inner_tensor, _call_custom_autograd_function_in_pre_dispatch |
| [`torch/export/decomp_utils.py`](../../../../OSS/pytorch/torch/export/decomp_utils.py) | Python module; top-level: __all__, PRESERVED_ATEN_CIA_OPS, CustomDecompTable |
| [`torch/export/dynamic_shapes.py`](../../../../OSS/pytorch/torch/export/dynamic_shapes.py) | Python module; top-level: __all__, log, _DimHintType, _DimHint, Dim, _Dim, _StaticDim |
| [`torch/export/experimental/__init__.py`](../../../../OSS/pytorch/torch/export/experimental/__init__.py) | Python module; top-level: _InputT, _RetT, __all__, _copy_graph_module_and_signature, _remove_detach_pass, _export_forward_backward, _sticky_export |
| [`torch/export/experimental/_utils.py`](../../../../OSS/pytorch/torch/export/experimental/_utils.py) | Python module; top-level: __all__, logger, _get_main_cpp_file, _get_make_file |
| [`torch/export/exported_program.py`](../../../../OSS/pytorch/torch/export/exported_program.py) | Python module; top-level: __all__, PassType, ModuleCallSignature, ModuleCallEntry, _disable_prexisiting_fake_mode, _fx_collection_equivalence_fn, _AUTOGRAD_ALIAS_BACKEND_KEYS_TO_OVERRIDE |
| [`torch/export/graph_signature.py`](../../../../OSS/pytorch/torch/export/graph_signature.py) | Python module; top-level: __all__, TensorArgument, TokenArgument, SymIntArgument, SymFloatArgument, SymBoolArgument, CustomObjArgument |
| [`torch/export/passes/__init__.py`](../../../../OSS/pytorch/torch/export/passes/__init__.py) | Python module; top-level: __all__, move_to_device_pass |
| [`torch/export/pt2_archive/__init__.py`](../../../../OSS/pytorch/torch/export/pt2_archive/__init__.py) | Python module; top-level: __all__ |
| [`torch/export/pt2_archive/_package.py`](../../../../OSS/pytorch/torch/export/pt2_archive/_package.py) | Python module; top-level: DEFAULT_PICKLE_PROTOCOL, AOTI_FILES, logger, is_pt2_package, PT2ArchiveWriter, PT2ArchiveReader, _package_aoti_files |
| [`torch/export/pt2_archive/_package_weights.py`](../../../../OSS/pytorch/torch/export/pt2_archive/_package_weights.py) | Python module; top-level: _end_ptr, TensorProperties, Weights, get_complete_tensor, group_weights |
| [`torch/export/pt2_archive/constants.py`](../../../../OSS/pytorch/torch/export/pt2_archive/constants.py) | Python module; top-level: AOTINDUCTOR_DIR, ARCHIVE_FORMAT_PATH, ARCHIVE_FORMAT_VALUE, ARCHIVE_ROOT_NAME, ARCHIVE_VERSION_PATH, ARCHIVE_VERSION_VALUE, CONSTANTS_DIR |
| [`torch/export/unflatten.py`](../../../../OSS/pytorch/torch/export/unflatten.py) | Python module; top-level: log, __all__, _AttrKind, _TensorID, RUN_WITH_INTERPRETER, _disable_interpreter, _assign_attr |
| [`torch/fft/__init__.py`](../../../../OSS/pytorch/torch/fft/__init__.py) | Python module; top-level: __all__, Tensor, fft, ifft, fft2, ifft2, fftn |
| [`torch/foreach/__init__.py`](../../../../OSS/pytorch/torch/foreach/__init__.py) | Python module; top-level: __all__, _P, _R, _ScalarT, _Scalar, _ScalarList, _TensorList; Operations over lists of tensors. |
| [`torch/func/__init__.py`](../../../../OSS/pytorch/torch/func/__init__.py) | Python module; top-level: __all__ |
| [`torch/func/_random.py`](../../../../OSS/pytorch/torch/func/_random.py) | Python module; top-level: _RANDINT_DTYPE_RANGE, _as_int64, key, split, fold_in, normal_, normal; Stateless PRNG APIs. |
| [`torch/futures/__init__.py`](../../../../OSS/pytorch/torch/futures/__init__.py) | Python module; top-level: __all__, T, S, Future, collect_all, wait_all |
| [`torch/fx/README.md`](../../../../OSS/pytorch/torch/fx/README.md) | Documentation: FX Technical Overview; Table of Contents; Introduction; Use Cases ##; opening: FX is a toolkit for pass writers to facilitate Python-to-Python transformation of `nn.Module` instances. This toolki… |
| [`torch/fx/__init__.py`](../../../../OSS/pytorch/torch/fx/__init__.py) | Python module; top-level: __all__; FX is a toolkit for developers to use to transform ``nn.Module`` instances. |
| [`torch/fx/_compatibility.py`](../../../../OSS/pytorch/torch/fx/_compatibility.py) | Python module; top-level: _BACK_COMPAT_OBJECTS, _MARKED_WITH_COMPATIBILITY, _T, compatibility |
| [`torch/fx/_graph_pickler.py`](../../../../OSS/pytorch/torch/fx/_graph_pickler.py) | Python module; top-level: dill, _SymNodeT, _ops_filter_safe, _node_metadata_key_filter_safe, Options, _unpickle_as_none, _unpickle_as_weakref |
| [`torch/fx/_lazy_graph_module.py`](../../../../OSS/pytorch/torch/fx/_lazy_graph_module.py) | Python module; top-level: _use_lazy_graph_module_flag, _force_skip_lazy_graph_module_flag, _force_skip_lazy_graph_module, _use_lazy_graph_module, _get_graph_module_cls, _make_graph_module, _unwrap_lazy_graph_mo… |
| [`torch/fx/_pytree.py`](../../../../OSS/pytorch/torch/fx/_pytree.py) | Python module; top-level: FlattenFnSpec, FlattenFnExactMatchSpec, FlattenFuncSpec, FlattenFuncExactMatchSpec, SUPPORTED_NODES, SUPPORTED_NODES_EXACT_MATCH, _T |
| [`torch/fx/_symbolic_trace.py`](../../../../OSS/pytorch/torch/fx/_symbolic_trace.py) | Python module; top-level: log, HAS_VARSTUFF, _F, _P, _T, _orig_module_call, _orig_module_getattr |
| [`torch/fx/_utils.py`](../../../../OSS/pytorch/torch/fx/_utils.py) | Python module; top-level: lazy_format_graph_code, _format_graph_code, first_call_function_nn_module_stack, get_node_context |
| [`torch/fx/annotate.py`](../../../../OSS/pytorch/torch/fx/annotate.py) | Python module; top-level: __all__, annotate |
| [`torch/fx/config.py`](../../../../OSS/pytorch/torch/fx/config.py) | Python module; top-level: disable_progress, verbose_progress, do_not_emit_stack_traces |
| [`torch/fx/experimental/__init__.py`](../../../../OSS/pytorch/torch/fx/experimental/__init__.py) | Python module |
| [`torch/fx/experimental/_backward_state.py`](../../../../OSS/pytorch/torch/fx/experimental/_backward_state.py) | Python module; top-level: BackwardState |
| [`torch/fx/experimental/_config.py`](../../../../OSS/pytorch/torch/fx/experimental/_config.py) | Python module; top-level: no_data_dependent_graph_break, translation_validation, translation_validation_timeout, translation_validation_no_bisect, check_shape_env_recorded_events, extended_debug_guard_added, ex… |
| [`torch/fx/experimental/_constant_symnode.py`](../../../../OSS/pytorch/torch/fx/experimental/_constant_symnode.py) | Python module; top-level: ConstantIntNode |
| [`torch/fx/experimental/_dynamism.py`](../../../../OSS/pytorch/torch/fx/experimental/_dynamism.py) | Python module; top-level: KeyPath, NonTensorShapeFn, __all__, normalize_source_name, module_to_nested_dict, track_dynamism_across_examples, clone_and_convert_to_meta |
| [`torch/fx/experimental/_size_hinting.py`](../../../../OSS/pytorch/torch/fx/experimental/_size_hinting.py) | Python module; top-level: log, SYMPY_FACTOR_MAX_FREE_SYMBOLS, SYMPY_SUBS_MAX_SYMBOL_REPLACEMENT_PRODUCT, _sympy_subs, _maybe_realize_expr, _guarding_hint_or_throw_base, _get_unbacked_replacements; Size hinting … |
| [`torch/fx/experimental/_spec_binding.py`](../../../../OSS/pytorch/torch/fx/experimental/_spec_binding.py) | Python module; top-level: _walk_spec, _bind_spec_to_args; Bind a ``ShapesSpec``/``ParamsSpec`` to a callable's flat ``(args, kwargs)``. |
| [`torch/fx/experimental/accelerator_partitioner.py`](../../../../OSS/pytorch/torch/fx/experimental/accelerator_partitioner.py) | Python module; top-level: DAGNode, DAG, PartitionResult, reset_partition_device, combine_two_partitions, set_parents_and_children, reorganize_partitions |
| [`torch/fx/experimental/const_fold.py`](../../../../OSS/pytorch/torch/fx/experimental/const_fold.py) | Python module; top-level: __all__, FoldedGraphModule, _inline_module, get_unique_attr_name_in_module, split_const_subgraphs |
| [`torch/fx/experimental/debug.py`](../../../../OSS/pytorch/torch/fx/experimental/debug.py) | Python module; top-level: __all__, set_trace |
| [`torch/fx/experimental/dynamic_spec.py`](../../../../OSS/pytorch/torch/fx/experimental/dynamic_spec.py) | Python module; top-level: log, __all__, _INDENT, STATIC, _SPEC_SHAPE_ENV, _SPEC_SHAPE_ENV_LOCK, _get_spec_shape_env; Spec types for controlling what is dynamic in compiled/exported code. |
| [`torch/fx/experimental/graph_gradual_typechecker.py`](../../../../OSS/pytorch/torch/fx/experimental/graph_gradual_typechecker.py) | Python module; top-level: _T, _P, _INFERENCE_RULES, _REFINEMENT_RULES, _RULES, __all__, expand_to_tensor_dim |
| [`torch/fx/experimental/merge_matmul.py`](../../../../OSS/pytorch/torch/fx/experimental/merge_matmul.py) | Python module; top-level: split_result_tensors, may_depend_on, are_nodes_independent, merge_matmul |
| [`torch/fx/experimental/meta_tracer.py`](../../../../OSS/pytorch/torch/fx/experimental/meta_tracer.py) | Python module; top-level: _C, __all__, embedding_override, nn_layernorm_override, torch_relu_override, torch_nn_relu_override, functional_relu_override |
| [`torch/fx/experimental/migrate_gradual_types/__init__.py`](../../../../OSS/pytorch/torch/fx/experimental/migrate_gradual_types/__init__.py) | Python module |
| [`torch/fx/experimental/migrate_gradual_types/constraint.py`](../../../../OSS/pytorch/torch/fx/experimental/migrate_gradual_types/constraint.py) | Python module; top-level: __all__, Constraint, Conj, Disj, Prod, T, F |
| [`torch/fx/experimental/migrate_gradual_types/constraint_generator.py`](../../../../OSS/pytorch/torch/fx/experimental/migrate_gradual_types/constraint_generator.py) | Python module; top-level: _T, _P, _SymbolDict, _INFERENCE_RULES, MAX_TENSOR_RANK, __all__, register_inference_rule |
| [`torch/fx/experimental/migrate_gradual_types/constraint_transformation.py`](../../../../OSS/pytorch/torch/fx/experimental/migrate_gradual_types/constraint_transformation.py) | Python module; top-level: __all__, _TransformFn, _TRANSFORMATION_RULES, register_transformation_rule, valid_index, transform_transpose, transform_index_select |
| [`torch/fx/experimental/migrate_gradual_types/operation.py`](../../../../OSS/pytorch/torch/fx/experimental/migrate_gradual_types/operation.py) | Python module; top-level: op_add, op_sub, op_mul, op_div, op_eq, op_neq, op_imp |
| [`torch/fx/experimental/migrate_gradual_types/transform_to_z3.py`](../../../../OSS/pytorch/torch/fx/experimental/migrate_gradual_types/transform_to_z3.py) | Python module; top-level: __all__, _Z3Expr, _Z3Result |
| [`torch/fx/experimental/migrate_gradual_types/util.py`](../../../../OSS/pytorch/torch/fx/experimental/migrate_gradual_types/util.py) | Python module; top-level: gen_tvar, gen_dvar, gen_bvar, gen_tensor_dims, gen_nat_constraints |
| [`torch/fx/experimental/migrate_gradual_types/z3_types.py`](../../../../OSS/pytorch/torch/fx/experimental/migrate_gradual_types/z3_types.py) | Python module |
| [`torch/fx/experimental/normalize.py`](../../../../OSS/pytorch/torch/fx/experimental/normalize.py) | Python module; top-level: NormalizeArgs, NormalizeOperators |
| [`torch/fx/experimental/optimization.py`](../../../../OSS/pytorch/torch/fx/experimental/optimization.py) | Python module; top-level: __all__, _parent_name, matches_module_pattern, replace_node_module, fuse, remove_dropout, extract_subgraph |
| [`torch/fx/experimental/partitioner_utils.py`](../../../../OSS/pytorch/torch/fx/experimental/partitioner_utils.py) | Python module; top-level: Partition, Device, NodeLatency, PartitionLatency, PartitionMode, PartitionerConfig, get_extra_size_of |
| [`torch/fx/experimental/proxy_tensor.py`](../../../../OSS/pytorch/torch/fx/experimental/proxy_tensor.py) | Python source: fake_signature, decompose, _NoDefault, _HasMeta, is_sym_node, _DisableUpdateTensorTracker, _is_proxy_tensor_update_tensor_tracker_disabled, _proxy_tensor_disable_update_tensor_tracker |
| [`torch/fx/experimental/recording.py`](../../../../OSS/pytorch/torch/fx/experimental/recording.py) | Python module; top-level: _P, _R, log, trace_shape_events_log, __all__, ShapeEnvEvent, NEST |
| [`torch/fx/experimental/refinement_types.py`](../../../../OSS/pytorch/torch/fx/experimental/refinement_types.py) | Python module; top-level: Equality |
| [`torch/fx/experimental/rewriter.py`](../../../../OSS/pytorch/torch/fx/experimental/rewriter.py) | Python module; top-level: AST_Rewriter, RewritingTracer, _rewrite |
| [`torch/fx/experimental/schema_type_annotation.py`](../../../../OSS/pytorch/torch/fx/experimental/schema_type_annotation.py) | Python module; top-level: __all__, AnnotateTypesWithSchema |
| [`torch/fx/experimental/sym_node.py`](../../../../OSS/pytorch/torch/fx/experimental/sym_node.py) | Python module; top-level: log, sym_node_log, _NO_HINT, HintType, __all__, _to_symtype, _to_symtype |
| [`torch/fx/experimental/symbolic_shapes.py`](../../../../OSS/pytorch/torch/fx/experimental/symbolic_shapes.py) | Python module; top-level: InputList, DimList, log, guarding_hint_or_throw, guarding_hint_or_throw, guarding_hint_or_throw, guarding_hint_or_throw |
| [`torch/fx/experimental/unification/LICENSE.txt`](../../../../OSS/pytorch/torch/fx/experimental/unification/LICENSE.txt) | Documentation; opening: Copyright (c) 2014 Matthew Rocklin |
| [`torch/fx/experimental/unification/__init__.py`](../../../../OSS/pytorch/torch/fx/experimental/unification/__init__.py) | Python module |
| [`torch/fx/experimental/unification/core.py`](../../../../OSS/pytorch/torch/fx/experimental/unification/core.py) | Python source: _reify, _reify, _reify, _reify, _reify, reify, _unify, unify |
| [`torch/fx/experimental/unification/dispatch.py`](../../../../OSS/pytorch/torch/fx/experimental/unification/dispatch.py) | Python module; top-level: namespace, dispatch |
| [`torch/fx/experimental/unification/match.py`](../../../../OSS/pytorch/torch/fx/experimental/unification/match.py) | Python module; top-level: Dispatcher, VarDispatcher, global_namespace, match, supercedes, edge, ordering |
| [`torch/fx/experimental/unification/more.py`](../../../../OSS/pytorch/torch/fx/experimental/unification/more.py) | Python module; top-level: __all__, unifiable, reify_object, _reify_object_dict, _reify_object_slots, _reify, unify_object |
| [`torch/fx/experimental/unification/multipledispatch/__init__.py`](../../../../OSS/pytorch/torch/fx/experimental/unification/multipledispatch/__init__.py) | Python module |
| [`torch/fx/experimental/unification/multipledispatch/conflict.py`](../../../../OSS/pytorch/torch/fx/experimental/unification/multipledispatch/conflict.py) | Python module; top-level: __all__, AmbiguityWarning, supercedes, consistent, ambiguous, ambiguities, super_signature |
| [`torch/fx/experimental/unification/multipledispatch/core.py`](../../../../OSS/pytorch/torch/fx/experimental/unification/multipledispatch/core.py) | Python source: dispatch, _df, ismethod |
| [`torch/fx/experimental/unification/multipledispatch/dispatcher.py`](../../../../OSS/pytorch/torch/fx/experimental/unification/multipledispatch/dispatcher.py) | Python module; top-level: _T, __all__, MDNotImplementedError, ambiguity_warn, halt_ordering, restart_ordering, variadic_signature_matches_iter |
| [`torch/fx/experimental/unification/multipledispatch/utils.py`](../../../../OSS/pytorch/torch/fx/experimental/unification/multipledispatch/utils.py) | Python module; top-level: _T, __all__, raises, expand_tuples, _toposort, reverse_dict, groupby |
| [`torch/fx/experimental/unification/multipledispatch/variadic.py`](../../../../OSS/pytorch/torch/fx/experimental/unification/multipledispatch/variadic.py) | Python module; top-level: __all__, VariadicSignatureType, isvariadic, VariadicSignatureMeta, Variadic |
| [`torch/fx/experimental/unification/unification_tools.py`](../../../../OSS/pytorch/torch/fx/experimental/unification/unification_tools.py) | Python module; top-level: _K, _V, _K2, _V2, _T, __all__, _get_factory |
| [`torch/fx/experimental/unification/utils.py`](../../../../OSS/pytorch/torch/fx/experimental/unification/utils.py) | Python module; top-level: _T, __all__, hashable, transitive_get, raises, _toposort, reverse_dict |
| [`torch/fx/experimental/unification/variable.py`](../../../../OSS/pytorch/torch/fx/experimental/unification/variable.py) | Python module; top-level: _global_logic_variables, _glv, Var, var, vars, isvar, isvar |
| [`torch/fx/experimental/unify_refinements.py`](../../../../OSS/pytorch/torch/fx/experimental/unify_refinements.py) | Python module; top-level: __all__, infer_symbolic_types_single_pass, infer_symbolic_types, convert_eq, unify_eq, substitute_solution_one_type, substitute_all_types |
| [`torch/fx/experimental/validator.py`](../../../../OSS/pytorch/torch/fx/experimental/validator.py) | Python module; top-level: log, _R, translation_validation_enabled, translation_validation_timeout, _assert_z3_installed_if_tv_set, ValidationException, BisectValidationException |
| [`torch/fx/graph.py`](../../../../OSS/pytorch/torch/fx/graph.py) | Python source: _CustomBuiltin, _register_custom_builtin, _is_magic, _snake_case, _is_from_torch, _Namespace, __init__, create_name |
| [`torch/fx/graph_module.py`](../../../../OSS/pytorch/torch/fx/graph_module.py) | Python module; top-level: __all__, _USER_PRESERVED_ATTRIBUTES_KEY, FX_GRAPH_MODULE_FILE_PREFIX, _EvalCacheLoader, _loader, _share_torchbind_and_process_group, _share_torchbind_and_process_group_on_deepcopy |
| [`torch/fx/immutable_collections.py`](../../../../OSS/pytorch/torch/fx/immutable_collections.py) | Python module; top-level: __all__, _help_mutation, _T, _KT, _VT, _no_mutation, immutable_list |
| [`torch/fx/interpreter.py`](../../../../OSS/pytorch/torch/fx/interpreter.py) | Python module; top-level: log, __all__, _format_fx_node, Interpreter, Transformer |
| [`torch/fx/node.py`](../../../../OSS/pytorch/torch/fx/node.py) | Python module; top-level: __all__, log, BaseArgumentTypes, base_types, Target, Argument, ArgumentT |
| [`torch/fx/operator_schemas.py`](../../../../OSS/pytorch/torch/fx/operator_schemas.py) | Python module; top-level: __all__, ArgsKwargsPair, _manual_overrides, _nonzero_schemas, _FakeGlobalNamespace, _type_eval_globals, _torchscript_type_to_python_type |
| [`torch/fx/passes/README.md`](../../../../OSS/pytorch/torch/fx/passes/README.md) | Documentation: FX Pass Infrastructure; Code Structure; opening: * [infra](infra) - Common infrastructure, such as PassManager, PassBase * [partitioner.py](infra/partitioner.py) - backe… |
| [`torch/fx/passes/__init__.py`](../../../../OSS/pytorch/torch/fx/passes/__init__.py) | Python module |
| [`torch/fx/passes/_tensorify_python_scalars.py`](../../../../OSS/pytorch/torch/fx/passes/_tensorify_python_scalars.py) | Python module; top-level: __all__, log, graph_code_log, SUPPORTED_OPS, SUPPORTED_METHOD_OPS, tensorify_python_scalars, _tensorify_impl |
| [`torch/fx/passes/annotate_getitem_nodes.py`](../../../../OSS/pytorch/torch/fx/passes/annotate_getitem_nodes.py) | Python module; top-level: annotate_getitem_nodes |
| [`torch/fx/passes/backends/__init__.py`](../../../../OSS/pytorch/torch/fx/passes/backends/__init__.py) | Python module |
| [`torch/fx/passes/backends/cudagraphs.py`](../../../../OSS/pytorch/torch/fx/passes/backends/cudagraphs.py) | Python module; top-level: __all__, CudaGraphsSupport, partition_cudagraphs |
| [`torch/fx/passes/canonicalize.py`](../../../../OSS/pytorch/torch/fx/passes/canonicalize.py) | Python module; top-level: __all__, _IN_PLACE_OPERATORS, _computation_node_key, _canonical_node_key, _is_safe_to_reorder, rename_nodes_to_canonical, _sink_get_attr_nodes; Canonicalize an FX graph's node order an… |
| [`torch/fx/passes/dialect/__init__.py`](../../../../OSS/pytorch/torch/fx/passes/dialect/__init__.py) | Python module |
| [`torch/fx/passes/dialect/common/__init__.py`](../../../../OSS/pytorch/torch/fx/passes/dialect/common/__init__.py) | Python module |
| [`torch/fx/passes/dialect/common/cse_pass.py`](../../../../OSS/pytorch/torch/fx/passes/dialect/common/cse_pass.py) | Python module; top-level: aten, rand_ops, inplace_ops, get_CSE_banned_ops, CSEPass |
| [`torch/fx/passes/fake_tensor_prop.py`](../../../../OSS/pytorch/torch/fx/passes/fake_tensor_prop.py) | Python module; top-level: __all__, FakeTensorProp |
| [`torch/fx/passes/graph_drawer.py`](../../../../OSS/pytorch/torch/fx/passes/graph_drawer.py) | Python module; top-level: __all__, _COLOR_MAP, _HASH_COLOR_MAP, _WEIGHT_TEMPLATE |
| [`torch/fx/passes/graph_manipulation.py`](../../../../OSS/pytorch/torch/fx/passes/graph_manipulation.py) | Python module; top-level: __all__, replace_target_nodes_with, size_bytes, get_size_of_all_nodes, get_tensor_meta, get_size_of_node |
| [`torch/fx/passes/graph_transform_observer.py`](../../../../OSS/pytorch/torch/fx/passes/graph_transform_observer.py) | Python module; top-level: T, __all__, GraphTransformObserver |
| [`torch/fx/passes/infra/__init__.py`](../../../../OSS/pytorch/torch/fx/passes/infra/__init__.py) | Python module |
| [`torch/fx/passes/infra/partitioner.py`](../../../../OSS/pytorch/torch/fx/passes/infra/partitioner.py) | Python module; top-level: logger, Partition, _DependencyViewer, CapabilityBasedPartitioner |
| [`torch/fx/passes/infra/pass_base.py`](../../../../OSS/pytorch/torch/fx/passes/infra/pass_base.py) | Python module; top-level: __all__, PassResult, PassBase |
| [`torch/fx/passes/infra/pass_manager.py`](../../../../OSS/pytorch/torch/fx/passes/infra/pass_manager.py) | Python module; top-level: logger, __all__, pass_result_wrapper, _validate_pass_schedule_constraint, _topological_sort_passes, this_before_that_pass_constraint, PassManager |
| [`torch/fx/passes/net_min_base.py`](../../../../OSS/pytorch/torch/fx/passes/net_min_base.py) | Python module; top-level: __all__, _LOGGER, FxNetMinimizerBadModuleError, FxNetMinimizerRunFuncError, FxNetMinimizerResultMismatchError, _MinimizerSettingBase, _MinimizerBase |
| [`torch/fx/passes/operator_support.py`](../../../../OSS/pytorch/torch/fx/passes/operator_support.py) | Python module; top-level: __all__, TargetTypeName, SupportedArgumentDTypes, SupportDict, OperatorSupportBase, OperatorSupport, IsNodeSupported |
| [`torch/fx/passes/param_fetch.py`](../../../../OSS/pytorch/torch/fx/passes/param_fetch.py) | Python module; top-level: __all__, default_matching, module_fetch_book, extract_attrs_for_lowering, lift_lowering_attrs_to_nodes |
| [`torch/fx/passes/pass_manager.py`](../../../../OSS/pytorch/torch/fx/passes/pass_manager.py) | Python module; top-level: _P, _R, _T, logger, __all__, inplace_wrapper, log_hook |
| [`torch/fx/passes/regional_inductor.py`](../../../../OSS/pytorch/torch/fx/passes/regional_inductor.py) | Python module; top-level: _P, _R, logger, __all__, _dummy_wrapper, _disable_remat_for_regional_subcompile, _compile_submod |
| [`torch/fx/passes/regional_inductor_invoke_subgraph.py`](../../../../OSS/pytorch/torch/fx/passes/regional_inductor_invoke_subgraph.py) | Python module; top-level: logger, __all__, _compile_submod, _needs_inductor_compile, _compile_invoke_subgraph_nodes_with_inductor, _recursive_compile_invoke_subgraph_nodes, regional_inductor_invoke_subgraph |
| [`torch/fx/passes/reinplace.py`](../../../../OSS/pytorch/torch/fx/passes/reinplace.py) | Python module; top-level: __all__, _ViewType, _is_view_op, _get_view_type, _FunctionalizationMetadataProp, _schemas_match, _maybe_get_inplace_op |
| [`torch/fx/passes/runtime_assert.py`](../../../../OSS/pytorch/torch/fx/passes/runtime_assert.py) | Python module; top-level: __all__, log, graph_code_log, _get_example_value, _get_sym_val, insert_deferred_runtime_asserts |
| [`torch/fx/passes/shape_prop.py`](../../../../OSS/pytorch/torch/fx/passes/shape_prop.py) | Python module; top-level: __all__, TensorMetadata, _extract_tensor_metadata, ShapeProp |
| [`torch/fx/passes/split_module.py`](../../../../OSS/pytorch/torch/fx/passes/split_module.py) | Python module; top-level: __all__, log, _LOGGER, Partition, _is_read_in_partition, _get_attr_from_qualname, split_module |
| [`torch/fx/passes/split_utils.py`](../../../../OSS/pytorch/torch/fx/passes/split_utils.py) | Python module; top-level: __all__, getattr_recursive, setattr_recursive, Component, split_by_tags, move_non_tensor_nodes_on_boundary |
| [`torch/fx/passes/splitter_base.py`](../../../../OSS/pytorch/torch/fx/passes/splitter_base.py) | Python module; top-level: __all__, DEFAULT_MIN_ACC_MODULE_SIZE, DEFAULT_SKIP_FUSION, DEFAULT_ALLOW_NON_TENSOR, TRACKER_DUMP_PATH, NODES_SUFFIX, ALL_SUFFIX |
| [`torch/fx/passes/tests/__init__.py`](../../../../OSS/pytorch/torch/fx/passes/tests/__init__.py) | Python module |
| [`torch/fx/passes/tests/_test_split_utils.py`](../../../../OSS/pytorch/torch/fx/passes/tests/_test_split_utils.py) | Python module; top-level: TestMoveNonTensorNodesOnBoundary |
| [`torch/fx/passes/tests/test_pass_manager.py`](../../../../OSS/pytorch/torch/fx/passes/tests/test_pass_manager.py) | Python module; top-level: TestPassManager |
| [`torch/fx/passes/tools_common.py`](../../../../OSS/pytorch/torch/fx/passes/tools_common.py) | Python module; top-level: __all__, Tensors, TensorOrTensors, NodeList, NodeSet, Names, CALLABLE_NODE_OPS |
| [`torch/fx/passes/utils/__init__.py`](../../../../OSS/pytorch/torch/fx/passes/utils/__init__.py) | Python module |
| [`torch/fx/passes/utils/common.py`](../../../../OSS/pytorch/torch/fx/passes/utils/common.py) | Python module; top-level: __all__, HolderModule, lift_subgraph_as_module, compare_graphs |
| [`torch/fx/passes/utils/fuser_utils.py`](../../../../OSS/pytorch/torch/fx/passes/utils/fuser_utils.py) | Python module; top-level: topo_sort, validate_partition, fuse_as_graphmodule, insert_subgm, erase_nodes, fuse_by_partitions |
| [`torch/fx/passes/utils/matcher_utils.py`](../../../../OSS/pytorch/torch/fx/passes/utils/matcher_utils.py) | Python module; top-level: __all__, _init_logger, logger, InternalMatch, SubgraphMatcher |
| [`torch/fx/passes/utils/matcher_with_name_node_map_utils.py`](../../../../OSS/pytorch/torch/fx/passes/utils/matcher_with_name_node_map_utils.py) | Python module; top-level: __all__, _split_to_graph_and_name_node_map, SubgraphMatcherWithNameNodeMap |
| [`torch/fx/passes/utils/source_matcher_utils.py`](../../../../OSS/pytorch/torch/fx/passes/utils/source_matcher_utils.py) | Python module; top-level: __all__, _init_logger, logger, SourcePartition, get_source_partitions, check_subgraphs_connected |
| [`torch/fx/proxy.py`](../../../../OSS/pytorch/torch/fx/proxy.py) | Python module; top-level: __all__, log, annotation_log, _is_arbitrary_callable, _find_arbitrary_callable, Scope, ScopeContextManager |
| [`torch/fx/subgraph_rewriter.py`](../../../../OSS/pytorch/torch/fx/subgraph_rewriter.py) | Python module; top-level: __all__, Match, ReplacedPatterns, _replace_attributes, replace_pattern, replace_pattern_with_filters, _replace_pattern |
| [`torch/fx/tensor_type.py`](../../../../OSS/pytorch/torch/fx/tensor_type.py) | Python module; top-level: __all__, TensorType, _DynType, Dyn, is_consistent, is_more_precise |
| [`torch/fx/traceback.py`](../../../../OSS/pytorch/torch/fx/traceback.py) | Python module; top-level: _P, _R, log, __all__, current_meta, current_replay_node, _regional_inductor_subgraph_name_tls |
| [`torch/headeronly/BUCK.oss`](../../../../OSS/pytorch/torch/headeronly/BUCK.oss) | .oss text/data; first record: load("//tools/build_defs:glob_defs.bzl", "subdir_glob") |
| [`torch/headeronly/CMakeLists.txt`](../../../../OSS/pytorch/torch/headeronly/CMakeLists.txt) | Documentation: Main build file for torch/headeronly, except there's no build cuz this lib is header-only!; ---[ Configure macro file.; version.h is configure_file'd into this source directory (see; caffe2/CMake… |
| [`torch/headeronly/README.md`](../../../../OSS/pytorch/torch/headeronly/README.md) | Documentation: torch/headeronly; opening: The inlined C++ headers in the `torch::headeronly` namespace living in this subdirectory are completely decoupled from L… |
| [`torch/headeronly/REVIEW.md`](../../../../OSS/pytorch/torch/headeronly/REVIEW.md) | Documentation: `torch/headeronly` review guide; Compare migrations mechanically; Preserve the old API exactly; Isolate emitted symbols; opening: `torch/headeronly` contains APIs that third-party extensions comp… |
| [`torch/headeronly/build.bzl`](../../../../OSS/pytorch/torch/headeronly/build.bzl) | Build/configuration source; key forms: define_targets |
| [`torch/headeronly/core/AccumulateType.h`](../../../../OSS/pytorch/torch/headeronly/core/AccumulateType.h) | C/C++ source/header; notable declarations: AccumulateTypeDevice, AccumulateType |
| [`torch/headeronly/core/DeviceType.h`](../../../../OSS/pytorch/torch/headeronly/core/DeviceType.h) | C/C++ source/header; notable declarations: DeviceType |
| [`torch/headeronly/core/Dispatch.h`](../../../../OSS/pytorch/torch/headeronly/core/Dispatch.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/headeronly/core/Dispatch_v2.h`](../../../../OSS/pytorch/torch/headeronly/core/Dispatch_v2.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/headeronly/core/Layout.h`](../../../../OSS/pytorch/torch/headeronly/core/Layout.h) | C/C++ source/header; notable declarations: Layout |
| [`torch/headeronly/core/MemoryFormat.h`](../../../../OSS/pytorch/torch/headeronly/core/MemoryFormat.h) | C/C++ source/header; notable declarations: MemoryFormat |
| [`torch/headeronly/core/ScalarType.h`](../../../../OSS/pytorch/torch/headeronly/core/ScalarType.h) | C/C++ source/header; notable declarations: dummy_uint1_7_t, dummy_int1_7_t, ScalarType, CppTypeToScalarType, ScalarTypeToCPPType |
| [`torch/headeronly/core/TensorAccessor.h`](../../../../OSS/pytorch/torch/headeronly/core/TensorAccessor.h) | C/C++ source/header; notable declarations: DefaultPtrTraits, RestrictPtrTraits, ArrayRefCls, TensorAccessorBase, TensorAccessor, GenericPackedTensorAccessorBase, GenericPackedTensorAccessor, HeaderOnlyIndexBoun… |
| [`torch/headeronly/core/TransposeType.h`](../../../../OSS/pytorch/torch/headeronly/core/TransposeType.h) | C/C++ source/header; notable declarations: TransposeType |
| [`torch/headeronly/cpu/vec/intrinsics.h`](../../../../OSS/pytorch/torch/headeronly/cpu/vec/intrinsics.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/headeronly/cpu/vec/vec_half.h`](../../../../OSS/pytorch/torch/headeronly/cpu/vec/vec_half.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/headeronly/cuda/Atomic.h`](../../../../OSS/pytorch/torch/headeronly/cuda/Atomic.h) | C/C++ source/header; notable declarations: AtomicFPOp, Atomic |
| [`torch/headeronly/cuda/KernelUtils.h`](../../../../OSS/pytorch/torch/headeronly/cuda/KernelUtils.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/headeronly/cuda/detail/ROCmMacros.h`](../../../../OSS/pytorch/torch/headeronly/cuda/detail/ROCmMacros.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/headeronly/macros/Export.h`](../../../../OSS/pytorch/torch/headeronly/macros/Export.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/headeronly/macros/Macros.h`](../../../../OSS/pytorch/torch/headeronly/macros/Macros.h) | C/C++ source/header; notable declarations: RoCmAssertLit |
| [`torch/headeronly/macros/build.bzl`](../../../../OSS/pytorch/torch/headeronly/macros/build.bzl) | Build/configuration source; key forms: define_targets, initions |
| [`torch/headeronly/macros/cmake_macros.h.in`](../../../../OSS/pytorch/torch/headeronly/macros/cmake_macros.h.in) | Empty or comment-only .in file; retained for build, tooling, or test structure. |
| [`torch/headeronly/native/Math.h`](../../../../OSS/pytorch/torch/headeronly/native/Math.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/headeronly/native/cpu/zmath.h`](../../../../OSS/pytorch/torch/headeronly/native/cpu/zmath.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/headeronly/ovrsource_defs.bzl`](../../../../OSS/pytorch/torch/headeronly/ovrsource_defs.bzl) | Build/configuration source; key forms: define_torch_headeronly_ovrsource, define_ovrsource_targets, ines, ine_torch_headeronly_ovrsource |
| [`torch/headeronly/util/BFloat16-math.h`](../../../../OSS/pytorch/torch/headeronly/util/BFloat16-math.h) | C/C++ source/header; notable declarations: is_reduced_floating_point |
| [`torch/headeronly/util/BFloat16.h`](../../../../OSS/pytorch/torch/headeronly/util/BFloat16.h) | C/C++ source/header; notable declarations: alignas, from_bits_t, numeric_limits |
| [`torch/headeronly/util/Deprecated.h`](../../../../OSS/pytorch/torch/headeronly/util/Deprecated.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/headeronly/util/Exception.h`](../../../../OSS/pytorch/torch/headeronly/util/Exception.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/headeronly/util/Float4_e2m1fn_x2.h`](../../../../OSS/pytorch/torch/headeronly/util/Float4_e2m1fn_x2.h) | C/C++ source/header; notable declarations: alignas |
| [`torch/headeronly/util/Float8_e4m3fn.h`](../../../../OSS/pytorch/torch/headeronly/util/Float8_e4m3fn.h) | C/C++ source/header; notable declarations: alignas, from_bits_t, numeric_limits |
| [`torch/headeronly/util/Float8_e4m3fnuz.h`](../../../../OSS/pytorch/torch/headeronly/util/Float8_e4m3fnuz.h) | C/C++ source/header; notable declarations: alignas, from_bits_t, numeric_limits |
| [`torch/headeronly/util/Float8_e5m2.h`](../../../../OSS/pytorch/torch/headeronly/util/Float8_e5m2.h) | C/C++ source/header; notable declarations: alignas, from_bits_t, numeric_limits |
| [`torch/headeronly/util/Float8_e5m2fnuz.h`](../../../../OSS/pytorch/torch/headeronly/util/Float8_e5m2fnuz.h) | C/C++ source/header; notable declarations: alignas, from_bits_t, numeric_limits |
| [`torch/headeronly/util/Float8_e5m3fnu.h`](../../../../OSS/pytorch/torch/headeronly/util/Float8_e5m3fnu.h) | C/C++ source/header; notable declarations: alignas, from_bits_t, numeric_limits |
| [`torch/headeronly/util/Float8_e8m0fnu.h`](../../../../OSS/pytorch/torch/headeronly/util/Float8_e8m0fnu.h) | C/C++ source/header; notable declarations: alignas, from_bits_t, numeric_limits |
| [`torch/headeronly/util/Float8_fnuz_cvt.h`](../../../../OSS/pytorch/torch/headeronly/util/Float8_fnuz_cvt.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/headeronly/util/Half.h`](../../../../OSS/pytorch/torch/headeronly/util/Half.h) | C/C++ source/header; notable declarations: alignas, from_bits_t, numeric_limits |
| [`torch/headeronly/util/HeaderOnlyArrayRef.h`](../../../../OSS/pytorch/torch/headeronly/util/HeaderOnlyArrayRef.h) | C/C++ source/header; notable declarations: HeaderOnlyArrayRef |
| [`torch/headeronly/util/Load.h`](../../../../OSS/pytorch/torch/headeronly/util/Load.h) | C/C++ source/header; notable declarations: LoadImpl |
| [`torch/headeronly/util/MathConstants.h`](../../../../OSS/pytorch/torch/headeronly/util/MathConstants.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/headeronly/util/Metaprogramming.h`](../../../../OSS/pytorch/torch/headeronly/util/Metaprogramming.h) | C/C++ source/header; notable declarations: function_traits, infer_function_traits, make_function_traits, make_offset_index_sequence_impl, TupleTake |
| [`torch/headeronly/util/NumericUtils.h`](../../../../OSS/pytorch/torch/headeronly/util/NumericUtils.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/headeronly/util/TypeCast.h`](../../../../OSS/pytorch/torch/headeronly/util/TypeCast.h) | C/C++ source/header; notable declarations: needs_real, maybe_real, maybe_bool, static_cast_with_inter_type |
| [`torch/headeronly/util/TypeList.h`](../../../../OSS/pytorch/torch/headeronly/util/TypeList.h) | C/C++ source/header; notable declarations: false_t, typelist, size, to_tuple, from_tuple, concat, contains_impl, all |
| [`torch/headeronly/util/TypeSafeSignMath.h`](../../../../OSS/pytorch/torch/headeronly/util/TypeSafeSignMath.h) | C/C++ source/header; notable declarations: Half, BFloat16 |
| [`torch/headeronly/util/TypeTraits.h`](../../../../OSS/pytorch/torch/headeronly/util/TypeTraits.h) | C/C++ source/header; notable declarations: is_equality_comparable, is_hashable, is_function_type, is_instantiation_of, strip_class, is_functor, is_stateless_lambda__, is_stateless_lambda_ |
| [`torch/headeronly/util/bit_cast.h`](../../../../OSS/pytorch/torch/headeronly/util/bit_cast.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/headeronly/util/bits.h`](../../../../OSS/pytorch/torch/headeronly/util/bits.h) | C/C++ source/header; notable declarations: alignas |
| [`torch/headeronly/util/complex.h`](../../../../OSS/pytorch/torch/headeronly/util/complex.h) | C/C++ source/header; notable declarations: alignas |
| [`torch/headeronly/util/complex_math.h`](../../../../OSS/pytorch/torch/headeronly/util/complex_math.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/headeronly/util/complex_utils.h`](../../../../OSS/pytorch/torch/headeronly/util/complex_utils.h) | C/C++ source/header; notable declarations: is_complex, scalar_value_type, numeric_limits |
| [`torch/headeronly/util/copysign.h`](../../../../OSS/pytorch/torch/headeronly/util/copysign.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/headeronly/util/floating_point_utils.h`](../../../../OSS/pytorch/torch/headeronly/util/floating_point_utils.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/headeronly/util/irange.h`](../../../../OSS/pytorch/torch/headeronly/util/irange.h) | C/C++ source/header; notable declarations: integer_iterator, integer_range |
| [`torch/headeronly/util/jiterator_macros.h`](../../../../OSS/pytorch/torch/headeronly/util/jiterator_macros.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/headeronly/util/overflows.h`](../../../../OSS/pytorch/torch/headeronly/util/overflows.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/headeronly/util/qint32.h`](../../../../OSS/pytorch/torch/headeronly/util/qint32.h) | C/C++ source/header; notable declarations: alignas |
| [`torch/headeronly/util/qint8.h`](../../../../OSS/pytorch/torch/headeronly/util/qint8.h) | C/C++ source/header; notable declarations: alignas |
| [`torch/headeronly/util/quint2x4.h`](../../../../OSS/pytorch/torch/headeronly/util/quint2x4.h) | C/C++ source/header; notable declarations: alignas |
| [`torch/headeronly/util/quint4x2.h`](../../../../OSS/pytorch/torch/headeronly/util/quint4x2.h) | C/C++ source/header; notable declarations: alignas |
| [`torch/headeronly/util/quint8.h`](../../../../OSS/pytorch/torch/headeronly/util/quint8.h) | C/C++ source/header; notable declarations: alignas |
| [`torch/headeronly/util/shim_utils.h`](../../../../OSS/pytorch/torch/headeronly/util/shim_utils.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/headeronly/util/win32-headers.h`](../../../../OSS/pytorch/torch/headeronly/util/win32-headers.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/headeronly/version.h.in`](../../../../OSS/pytorch/torch/headeronly/version.h.in) | .in text/data; first record: "@TORCH_VERSION_MAJOR@.@TORCH_VERSION_MINOR@.@TORCH_VERSION_PATCH@" |
| [`torch/jit/__init__.py`](../../../../OSS/pytorch/torch/jit/__init__.py) | Python module; top-level: __all__, export_opnames, Error, annotate, script_if_tracing, isinstance, strict_fusion |
| [`torch/jit/_async.py`](../../../../OSS/pytorch/torch/jit/_async.py) | Python module; top-level: fork, wait; Async API. |
| [`torch/jit/_await.py`](../../../../OSS/pytorch/torch/jit/_await.py) | Python module; top-level: _awaitable, _awaitable_wait, _awaitable_nowait |
| [`torch/jit/_builtins.py`](../../../../OSS/pytorch/torch/jit/_builtins.py) | Python module; top-level: _builtin_table, _modules_containing_builtins, _builtin_ops, _gen_torch_functional_registered_ops, _functional_registered_ops, _is_special_functional_bound_op, _get_builtin_table |
| [`torch/jit/_check.py`](../../../../OSS/pytorch/torch/jit/_check.py) | Python module; top-level: AttributeTypeIsSupportedChecker |
| [`torch/jit/_dataclass_impls.py`](../../../../OSS/pytorch/torch/jit/_dataclass_impls.py) | Python module; top-level: _get_fake_filename, compose_fn, synthesize__init__, synthesize__repr__, synthesize__hash__, synthesize_equality, synthesize_inequality |
| [`torch/jit/_decomposition_utils.py`](../../../../OSS/pytorch/torch/jit/_decomposition_utils.py) | Python module; top-level: _register_decomposition |
| [`torch/jit/_decompositions.py`](../../../../OSS/pytorch/torch/jit/_decompositions.py) | Python module; top-level: aten, decomposition_table, function_name_set, _T, _P, check_decomposition_has_type_annotations, signatures_match |
| [`torch/jit/_freeze.py`](../../../../OSS/pytorch/torch/jit/_freeze.py) | Python module; top-level: freeze, run_frozen_optimizations, optimize_for_inference; Freezing. |
| [`torch/jit/_fuser.py`](../../../../OSS/pytorch/torch/jit/_fuser.py) | Python module; top-level: optimized_execution, fuser, last_executed_optimized_graph, _get_differentiable_graph_node, _graph_for, _script_method_graph_for, set_fusion_strategy |
| [`torch/jit/_ir_utils.py`](../../../../OSS/pytorch/torch/jit/_ir_utils.py) | Python module; top-level: _InsertPoint, insert_point_guard |
| [`torch/jit/_logging.py`](../../../../OSS/pytorch/torch/jit/_logging.py) | Python module; top-level: add_stat_value, set_logger, LockingLogger, AggregationType, NoopLogger, time_point |
| [`torch/jit/_monkeytype_config.py`](../../../../OSS/pytorch/torch/jit/_monkeytype_config.py) | Python module; top-level: _IS_MONKEYTYPE_INSTALLED, is_torch_native_class, get_type, get_optional_of_element_type, get_qualified_name, jit_code_filter |
| [`torch/jit/_passes/__init__.py`](../../../../OSS/pytorch/torch/jit/_passes/__init__.py) | Python module |
| [`torch/jit/_passes/_property_propagation.py`](../../../../OSS/pytorch/torch/jit/_passes/_property_propagation.py) | Python module; top-level: apply_input_props_using_example; Tools to help with tensor property propagation. |
| [`torch/jit/_pickle.py`](../../../../OSS/pytorch/torch/jit/_pickle.py) | Python module; top-level: build_intlist, build_tensorlist, build_doublelist, build_boollist, build_tensor_from_id, restore_type_tag |
| [`torch/jit/_recursive.py`](../../../../OSS/pytorch/torch/jit/_recursive.py) | Python module; top-level: ScriptMethodStub, PropertyStub, ignored_attributes, _compile_and_register_class, make_stub, make_stub_from_method, make_stubs_from_exported_methods |
| [`torch/jit/_script.py`](../../../../OSS/pytorch/torch/jit/_script.py) | Python module; top-level: _T, type_trace_db, ScriptFunction, _reduce, _get_type_trace_db, _get_function_from_type, _is_new_style_class; TorchScript. |
| [`torch/jit/_script.pyi`](../../../../OSS/pytorch/torch/jit/_script.pyi) | .pyi text/data; first record: from collections.abc import Callable, Iterator, Mapping |
| [`torch/jit/_serialization.py`](../../../../OSS/pytorch/torch/jit/_serialization.py) | Python module; top-level: save, load, validate_map_location, jit_module_from_flatbuffer, save_jit_module_to_flatbuffer, get_flatbuffer_module_info; Serialization. |
| [`torch/jit/_shape_functions.py`](../../../../OSS/pytorch/torch/jit/_shape_functions.py) | Python module; top-level: number, broadcast, broadcast_three, broadcast_one_three, adaptive_avg_pool2d, _copy, unary |
| [`torch/jit/_state.py`](../../../../OSS/pytorch/torch/jit/_state.py) | Python module; top-level: EnabledProxy, _enabled, disable, enable, _python_cu, _script_classes, _name_to_pyclass; JIT-related state. |
| [`torch/jit/_trace.py`](../../../../OSS/pytorch/torch/jit/_trace.py) | Python module; top-level: _flatten, _unflatten, R, P, _create_interpreter_name_lookup_fn, _unique_state_dict, ONNXTracedModule; Tracing. |
| [`torch/jit/annotations.py`](../../../../OSS/pytorch/torch/jit/annotations.py) | Python module; top-level: Module, EvalEnv, get_signature, is_function_or_method, is_vararg, get_param_names, check_fn |
| [`torch/jit/frontend.py`](../../../../OSS/pytorch/torch/jit/frontend.py) | Python module; top-level: _reserved_prefix, _reserved_names, _identifier_chars, is_reserved_name, pretty_node_names, node_start_tokens, FrontendError |
| [`torch/jit/generate_bytecode.py`](../../../../OSS/pytorch/torch/jit/generate_bytecode.py) | Python module; top-level: format_bytecode, generate_upgraders_bytecode |
| [`torch/jit/mobile/__init__.py`](../../../../OSS/pytorch/torch/jit/mobile/__init__.py) | Python module; top-level: _load_for_lite_interpreter, LiteScriptModule, _export_operator_list, _get_model_bytecode_version, _get_mobile_model_contained_types, _backport_for_mobile, _backport_for_mobile_to_buffe… |
| [`torch/jit/quantized.py`](../../../../OSS/pytorch/torch/jit/quantized.py) | Python module; top-level: QuantizedLinear, QuantizedLinearFP16, QuantizedRNNCellBase, QuantizedRNNCell, QuantizedLSTMCell, QuantizedGRUCell, QuantizedRNNBase |
| [`torch/jit/unsupported_tensor_ops.py`](../../../../OSS/pytorch/torch/jit/unsupported_tensor_ops.py) | Python module; top-level: execWrapper, _gen_unsupported_methods_properties, _list_unsupported_tensor_ops, __doc__ |
| [`torch/legacy/README.md`](../../../../OSS/pytorch/torch/legacy/README.md) | Documentation; opening: If you're looking for this legacy code please consider versions of PyTorch before 0.5 |
| [`torch/lib/libshm/CMakeLists.txt`](../../../../OSS/pytorch/torch/lib/libshm/CMakeLists.txt) | Documentation: Torch packages supposes libraries prefix is "lib"; opening: project(libshm C CXX) cmake_minimum_required(VERSION 3.27 FATAL_ERROR) |
| [`torch/lib/libshm/alloc_info.h`](../../../../OSS/pytorch/torch/lib/libshm/alloc_info.h) | C/C++ source/header; notable declarations: AllocInfo |
| [`torch/lib/libshm/core.cpp`](../../../../OSS/pytorch/torch/lib/libshm/core.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/lib/libshm/err.h`](../../../../OSS/pytorch/torch/lib/libshm/err.h) | C/C++ source/header; follow included declarations and callers |
| [`torch/lib/libshm/libshm.h`](../../../../OSS/pytorch/torch/lib/libshm/libshm.h) | C/C++ source/header; notable declarations: THManagedMapAllocatorInit, THManagedMapAllocator |
| [`torch/lib/libshm/manager.cpp`](../../../../OSS/pytorch/torch/lib/libshm/manager.cpp) | C/C++ source/header; notable declarations: ClientSession, pollfd |
| [`torch/lib/libshm/socket.h`](../../../../OSS/pytorch/torch/lib/libshm/socket.h) | C/C++ source/header; notable declarations: Socket, sockaddr_un, pollfd, ManagerSocket, ManagerServerSocket, stat, ClientSocket |
| [`torch/lib/libshm_windows/CMakeLists.txt`](../../../../OSS/pytorch/torch/lib/libshm_windows/CMakeLists.txt) | Documentation; opening: if(NOT LIBSHM_INSTALL_LIB_SUBDIR) set(LIBSHM_INSTALL_BIN_SUBDIR "bin" CACHE PATH "libshm install binary directory") set(… |
| [`torch/lib/libshm_windows/core.cpp`](../../../../OSS/pytorch/torch/lib/libshm_windows/core.cpp) | C/C++ source/header; follow included declarations and callers |
| [`torch/lib/libshm_windows/libshm.h`](../../../../OSS/pytorch/torch/lib/libshm_windows/libshm.h) | C/C++ source/header; notable declarations: SHM_API |
| [`torch/linalg/__init__.py`](../../../../OSS/pytorch/torch/linalg/__init__.py) | Python module; top-level: common_notes, cross, cholesky, cholesky_ex, inv, solve_ex, inv_ex |

</details>

<!-- OSS_CURRICULUM_BACKLINKS:v1 -->
## Curriculum connections

These readings connect the implementation in this component to its theory and practice. Use the source line in each reading to follow the same behavior back into code.

### Original readings and projects
- [Module 06 — Framework Landscape and Interoperability](../../../originals/pytorch-systems-and-deployment-curriculum/modules/06-framework-landscape-and-interoperability.md)
- [Module 29 — FX Graphs and Program Transforms](../../../originals/pytorch-systems-and-deployment-curriculum/modules/29-fx-graphs-and-program-transforms.md)
- [Module 50 — Training–Serving Parallelism Bridge](../../../originals/pytorch-systems-and-deployment-curriculum/modules/50-training-serving-parallelism-bridge.md)
- [Module 51 — `torch.export` and Program Capture](../../../originals/pytorch-systems-and-deployment-curriculum/modules/51-torch-export-and-program-capture.md)
- [Module 54 — TensorRT and Torch-TensorRT](../../../originals/pytorch-systems-and-deployment-curriculum/modules/54-tensorrt-and-torch-tensorrt.md)

### Combined weekly plans
- [Week 01: Reproducible lab and a useful serving baseline](../../../weeks/week-01.md)
- [Week 15: FX graphs and torch.compile](../../../weeks/week-15.md)
- [Week 16: Guards, functionalization and compiler debugging](../../../weeks/week-16.md)
- [Week 26: Distributed fundamentals on available hardware](../../../weeks/week-26.md)
- [Week 27: DDP, sharding and failure recovery](../../../weeks/week-27.md)
- [Week 28: torch.export, ONNX and artifact contracts](../../../weeks/week-28.md)
- [Week 33: Runtime alternatives and deployment choices](../../../weeks/week-33.md)
- [Week 36: Buffer 3 — deployment and contribution repairs](../../../weeks/week-36.md)
- [Week 38: Portfolio, interviews and systems explanations](../../../weeks/week-38.md)
- [Week 39: Final assessment and the next specialization](../../../weeks/week-39.md)
