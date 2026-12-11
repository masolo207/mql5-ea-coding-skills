# Native ML source review

Authoring date: 2026-12-11. Scope: original engineering guidance synthesized from targeted online primary API documentation, MetaQuotes books and community articles; not copied source code, not a native compiler certification. Community examples are illustrations, not normative API contracts or profitability evidence. No third-party code or book redistributed.

| Skill | Source cross-check and design correction |
|---|---|
| native-ml-mql5 | MQL5 matrix reference and AlgoBook distinguish numerical primitives from training loop; ONNX intro documents execution, ALGLIB CodeBase verifies MQL5 port. Inspect installed API instead of inventing signatures. |
| ml-rolling-window-training | CopyRates physical order and OnTick semantics; embedded MLP and regime EA illustrate retraining. Correct assumption that a new bar guarantees ready history; delayed labels, strict eviction and warm-up explicitly defined. |
| ml-feature-engineering | CopyRates/CopyBuffer/iBarShift; CandleCode and regime classifier illustrate representation. Exclude future pivots and train-wide scaling; identical feature path required. |
| ml-trade-labeling | Meta-labeling/triple-barrier article gives method (partly Python); tick history and tester docs distinguish path evidence. Implement native replay, reject ambiguous OHLC and account for shadow candidates. |
| ml-knn-pattern-matching | KNN and CandleCode articles; ALGLIB port lists nearest-neighbor capability. Require scaling, tie/zero-distance policy, support and calibration limits. |
| ml-logistic-regression | Native logistic and online filter articles show SGD; correct feedback selection issue and changing scaler semantics; stable fused gradient and unique label updates. |
| ml-ridge-regression | Ridge article and matrix solver reference; stable augmented least squares with explicit penalty convention rather than matrix inverse. |
| ml-decision-forest | Standard Library Explorer Parts 15/16 show builder and embedded fit. Require installed header/compile probe; chronological validation rather than OOB claim. |
| ml-neural-network-training | NeuroBook, matrix ML API and embedded MLP article. Backprop shape/loss reductions, no double activation derivative, bounded fit and seed evidence. |
| ml-regime-detection | Native K-means article and regime EA. Distinguish descriptive clusters from future labels; align cluster identities and unknown handling. |
| ml-model-validation | Matrix ML metrics, online filter article and backtest-overfitting research. Score predictions before updates, compare all candidates and separate calibration from ranking. |
| ml-model-drift-retraining | Concept drift survey and online/rolling MQL5 examples. Separate feature and concept drift, delayed labels, guarded replacement and recovery. |
| ml-strategy-tester-integration | Official tester, tick and time docs. Separate modeled/real tick coverage, pass isolation and wall/simulated clocks; no timer-as-thread assumption. |

Detailed URLs are in each SKILL.md and research-map.md. The community article attachments and installed ALGLIB headers have not been independently compiled or executed for this revision; signatures are deliberately verified by consuming agents against their installed build. The source review is static; all authored evals remain not-run. Test fixtures in the skills specify expected values, not observed outcomes.

## Second-pass corrections
Re-read the stored skills and cross-checked the official matrix API prototypes (including LstSq, Derivative and LossGradient), forest builder example, embedded MLP retrain, native KNN/ridge/K-means examples, CandleCode pivot selection and online SGD feedback. Added concrete math and timing fixtures to all applicable skills, native forest API discovery anchors, solver inconsistency probe, explicit delayed-gradient semantics, shadow quote path, model snapshot publication and trace contracts. The drift survey's full-text endpoint returned a browser challenge on re-open; added the independently indexed Gama et al. DOI instead of claiming full-text review. The community sample code is not redistributed.

The repository also contains original host-language checks for selected documented arithmetic and timeline fixtures. These verify the expected numbers and conceptual invariants only; they do not compile or exercise production MQL5, and do not establish trading efficacy.
