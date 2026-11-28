# Src / Transformers / Loss

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 15

## Component responsibility

This package/module participates in the Transformers runtime. Read the file map from entry point to helper, record input/output types, optional dependencies and state ownership, then find its closest tests and public callers.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`src/transformers/loss/__init__.py`#L1](../../../../OSS/transformers/src/transformers/loss/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/loss/loss_ctc.py`#L19](../../../../OSS/transformers/src/transformers/loss/loss_ctc.py#L19) | Compute the CTC (Connectionist Temporal Classification) loss.

Args:
    logits: Logits of shape `(batch, T, vocab_size)`.
    labels: Target labels of shape `(batch, U)`. Padded positions are expected to be filled with ; key declarations: ForCTCLoss **Declarations:** `ForCTCLoss` (L19). |
| [`src/transformers/loss/loss_d_fine.py`#L29](../../../../OSS/transformers/src/transformers/loss/loss_d_fine.py#L29) | Generates the non-uniform Weighting Function W(n) for bounding box regression.

Args:
    max_num_bins (int): Max number of the discrete bins.
    up (Tensor): Controls upper bounds of the sequence,
                 wher; key declarations: _set_aux_loss, _set_aux_loss2, weighting_function, translate_gt, bbox2distance, DFineLoss, DFineForObjectDetectionLoss **Declarations:** `_set_aux_loss` (L29), `_set_aux_loss2` (L33), `weighting_function` (L49), `translate_gt` (L74), `bbox2distance` (L137), `DFineLoss` (L165), `DFineForObjectDetectionLoss` (L303). |
| [`src/transformers/loss/loss_deformable_detr.py`#L22](../../../../OSS/transformers/src/transformers/loss/loss_deformable_detr.py#L22) | Python implementation/support module; key declarations: DeformableDetrHungarianMatcher, DeformableDetrImageLoss, DeformableDetrForSegmentationLoss, DeformableDetrForObjectDetectionLoss **Declarations:** `DeformableDetrHungarianMatcher` (L22), `DeformableDetrImageLoss` (L66), `DeformableDetrForSegmentationLoss` (L125), `DeformableDetrForObjectDetectionLoss` (L166). |
| [`src/transformers/loss/loss_deimv2.py`#L28](../../../../OSS/transformers/src/transformers/loss/loss_deimv2.py#L28) | Python implementation/support module; key declarations: Deimv2Loss, Deimv2ForObjectDetectionLoss **Declarations:** `Deimv2Loss` (L28), `Deimv2ForObjectDetectionLoss` (L190). |
| [`src/transformers/loss/loss_for_object_detection.py`#L37](../../../../OSS/transformers/src/transformers/loss/loss_for_object_detection.py#L37) | Compute the DICE loss, similar to generalized IOU for masks

Args:
    inputs: A float tensor of arbitrary shape.
            The predictions for each example.
    targets: A float tensor with the same shape as inputs. S; key declarations: dice_loss, sigmoid_focal_loss, ImageLoss, HungarianMatcher, _upcast, box_area, box_iou, generalized_box_iou **Declarations:** `dice_loss` (L37), `sigmoid_focal_loss` (L56), `ImageLoss` (L88), `HungarianMatcher` (L288), `_upcast` (L379), `box_area` (L387), `box_iou` (L404), `generalized_box_iou` (L420), `_max_by_axis` (L445), `NestedTensor` (L454), `nested_tensor_from_tensor_list` (L475), `_set_aux_loss` (L493) … 2 more top-level declarations. |
| [`src/transformers/loss/loss_grounding_dino.py`#L31](../../../../OSS/transformers/src/transformers/loss/loss_grounding_dino.py#L31) | Loss used in RetinaNet for dense detection: https://huggingface.co/papers/1708.02002.

Args:
    inputs (`torch.Tensor` of arbitrary shape):
        The predictions for each example.
    targets (`torch.Tensor` with the ; key declarations: sigmoid_focal_loss, GroundingDinoHungarianMatcher, GroundingDinoImageLoss, GroundingDinoForObjectDetectionLoss **Declarations:** `sigmoid_focal_loss` (L31), `GroundingDinoHungarianMatcher` (L70), `GroundingDinoImageLoss` (L135), `GroundingDinoForObjectDetectionLoss` (L224). |
| [`src/transformers/loss/loss_jev.py`#L18](../../../../OSS/transformers/src/transformers/loss/loss_jev.py#L18) | Compute stable log probabilities over the active options of each question.; key declarations: masked_log_softmax, ranked_probability_score, JevForDecisionLoss **Declarations:** `masked_log_softmax` (L18), `ranked_probability_score` (L29), `JevForDecisionLoss` (L38). |
| [`src/transformers/loss/loss_lsd.py`#L24](../../../../OSS/transformers/src/transformers/loss/loss_lsd.py#L24) | Lagrangian self-distillation (LSD) loss terms, and the Pocket TTS training loss built on them.; key declarations: _InputOnlyGrad, lsd_diagonal_loss, lsd_distillation_loss, end_of_speech_loss, PocketTTSForConditionalGenerationLoss **Declarations:** `_InputOnlyGrad` (L24), `lsd_diagonal_loss` (L40), `lsd_distillation_loss` (L64), `end_of_speech_loss` (L105), `PocketTTSForConditionalGenerationLoss` (L113). |
| [`src/transformers/loss/loss_lw_detr.py`#L43](../../../../OSS/transformers/src/transformers/loss/loss_lw_detr.py#L43) | Python implementation/support module; key declarations: LwDetrHungarianMatcher, LwDetrImageLoss, LwDetrForObjectDetectionLoss **Declarations:** `LwDetrHungarianMatcher` (L43), `LwDetrImageLoss` (L106), `LwDetrForObjectDetectionLoss` (L309). |
| [`src/transformers/loss/loss_rf_detr.py`#L39](../../../../OSS/transformers/src/transformers/loss/loss_rf_detr.py#L39) | Generated/copy-linked implementation from `transformers.models.mask2former.modeling_mask2former.sigmoid_cross_entropy_loss`; the repository checker resynchronizes copied blocks, so make the change in the source or deliberately change the copy relationship. Copied-from marker points to `transformers.models.mask2former.modeling_mask2former.sigmoid_cross_entropy_loss`. **Declarations:** `sigmoid_cross_entropy_loss` (L39), `pair_wise_sigmoid_cross_entropy_loss` (L59), `pair_wise_dice_loss` (L87), `sample_point` (L110), `sample_points_using_uncertainty` (L143), `RfDetrHungarianMatcher` (L192), `RfDetrImageLoss` (L299), `_set_aux_loss` (L401), `RfDetrForSegmentationLoss` (L409). |
| [`src/transformers/loss/loss_rnnt.py`#L25](../../../../OSS/transformers/src/transformers/loss/loss_rnnt.py#L25) | Compute standard RNN-T (RNN Transducer) loss (https://huggingface.co/papers/1211.3711).

Thin wrapper around [`torchaudio.functional.rnnt_loss`]. torchaudio is queried with `reduction="none"` to get
the per-sample negati; key declarations: rnnt_loss, ParakeetForRNNTLoss **Declarations:** `rnnt_loss` (L25), `ParakeetForRNNTLoss` (L90). |
| [`src/transformers/loss/loss_rt_detr.py`#L41](../../../../OSS/transformers/src/transformers/loss/loss_rt_detr.py#L41) | This class computes an assignment between the targets and the predictions of the network

For efficiency reasons, the targets don't include the no_object. Because of this, in general, there are more
predictions than targ; key declarations: _set_aux_loss, RTDetrHungarianMatcher, RTDetrLoss, RTDetrForObjectDetectionLoss **Declarations:** `_set_aux_loss` (L41), `RTDetrHungarianMatcher` (L45), `RTDetrLoss` (L135), `RTDetrForObjectDetectionLoss` (L432). |
| [`src/transformers/loss/loss_tdt.py`#L23](../../../../OSS/transformers/src/transformers/loss/loss_tdt.py#L23) | Compute TDT (Token-and-Duration Transducer) loss (https://arxiv.org/abs/2304.06795).

Ported from NeMo's `TDTLossPytorch` with anti-diagonal processing. Unlike standard RNNT loss, this loss trains both
the token predicti; key declarations: tdt_loss, ParakeetForTDTLoss **Declarations:** `tdt_loss` (L23), `ParakeetForTDTLoss` (L170). |
| [`src/transformers/loss/loss_utils.py`#L35](../../../../OSS/transformers/src/transformers/loss/loss_utils.py#L35) | Python implementation/support module; key declarations: fixed_cross_entropy, ForCausalLMLoss, ForMaskedLMLoss, ForSequenceClassificationLoss, ForQuestionAnsweringLoss, ForTokenClassification, ForSemanticSegmentationLoss **Declarations:** `fixed_cross_entropy` (L35), `ForCausalLMLoss` (L52), `ForMaskedLMLoss` (L77), `ForSequenceClassificationLoss` (L97), `ForQuestionAnsweringLoss` (L124), `ForTokenClassification` (L143), `ForSemanticSegmentationLoss` (L152). |

## Read this component as a system

1. Start from the file that defines the public entry point or main responsibility. Follow imports and callers into the neighboring package instead of reading the list alphabetically.
2. Record the input contract, key state, return/output contract, failure path and external dependencies. For tests, state what regression the assertions would catch.
3. Identify the closest production caller, documentation promise, or CI/test selector. Search adjacent package paths when a file is only a registration, generated artifact, fixture or script.
4. For documentation/assets/configuration, identify the page builder/runtime/test that consumes each file. For generated/vendor/lockfile/binary content, follow its source/provenance rather than treating it as handwritten implementation.

## Questions for the study notebook

- Which layer owns this component’s rule, and which layer consumes its output?
- Which user-visible behavior or test changes if a declaration, config value, or generated file changes?
- What are the important type, shape, serialization, optional-dependency, error and compatibility boundaries?
- Which other component must be read before a safe contribution can be proposed?

**Coverage note:** these 15 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
