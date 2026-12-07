"""مولّد تلقائياً — مكتبة setfit لـ APL.

مكتبة setfit للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية setfit، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SETFIT_FUNCS = {
    "سيتفيت_بيانات_إنشاء_سامبليس": "setfit.data.create_samples",
    "سيتفيت_بيانات_إنشاء_سامبليس_مولتيلابيل": "setfit.data.create_samples_multilabel",
    "سيتفيت_بيانات_إنشاء_فيوشوت_سبليتس": "setfit.data.create_fewshot_splits",
    "سيتفيت_بيانات_إنشاء_فيوشوت_سبليتس_مولتيلابيل": "setfit.data.create_fewshot_splits_multilabel",
    "سيتفيت_بيانات_جلب_تيمبلاتيد_داتاسيت": "setfit.data.get_templated_dataset",
    "سيتفيت_بيانات_جلب_كانديدات_لابيلس": "setfit.data.get_candidate_labels",
    "سيتفيت_بيانات_ضبط_فيت_داتاسيت": "setfit.data.SetFitDataset",
    "سيتفيت_بيانات_ضبط_فيت_داتاسيت_كولات_فن": "setfit.data.SetFitDataset.collate_fn",
    "سيتفيت_بيانات_عينة_داتاسيت": "setfit.data.sample_dataset",
    "سيتفيت_ترينير_BC_سينتينك_ترانسفورميرس_ترينير": "setfit.trainer.BCSentenceTransformersTrainer",
    "سيتفيت_ترينير_BC_سينتينك_ترانسفورميرس_ترينير_أضف_موديل_كارد_رد_نداء": "setfit.trainer.BCSentenceTransformersTrainer.add_model_card_callback",
    "سيتفيت_ترينير_BC_سينتينك_ترانسفورميرس_ترينير_سجل": "setfit.trainer.BCSentenceTransformersTrainer.log",
    "سيتفيت_ترينير_BC_سينتينك_ترانسفورميرس_ترينير_يفالوات": "setfit.trainer.BCSentenceTransformersTrainer.evaluate",
    "سيتفيت_ترينير_ترينير": "setfit.trainer.Trainer",
    "سيتفيت_ترينير_ترينير_أضف_رد_نداء": "setfit.trainer.Trainer.add_callback",
    "سيتفيت_ترينير_ترينير_ابلي_هيبيرباراميتيرس": "setfit.trainer.Trainer.apply_hyperparameters",
    "سيتفيت_ترينير_ترينير_احذف_رد_نداء": "setfit.trainer.Trainer.remove_callback",
    "سيتفيت_ترينير_ترينير_استدعاء_موديل_ينيت": "setfit.trainer.Trainer.call_model_init",
    "سيتفيت_ترينير_ترينير_اسحب_رد_نداء": "setfit.trainer.Trainer.pop_callback",
    "سيتفيت_ترينير_ترينير_بوش_إلى_هوب": "setfit.trainer.Trainer.push_to_hub",
    "سيتفيت_ترينير_ترينير_ترين": "setfit.trainer.Trainer.train",
    "سيتفيت_ترينير_ترينير_ترين_كلاسيفير": "setfit.trainer.Trainer.train_classifier",
    "سيتفيت_ترينير_ترينير_ترين_يمبيدينجس": "setfit.trainer.Trainer.train_embeddings",
    "سيتفيت_ترينير_ترينير_جلب_داتاسيت": "setfit.trainer.Trainer.get_dataset",
    "سيتفيت_ترينير_ترينير_داتاسيت_إلى_باراميتيرس": "setfit.trainer.Trainer.dataset_to_parameters",
    "سيتفيت_ترينير_ترينير_فريز": "setfit.trainer.Trainer.freeze",
    "سيتفيت_ترينير_ترينير_هيبيرباراميتير_سيرتش": "setfit.trainer.Trainer.hyperparameter_search",
    "سيتفيت_ترينير_ترينير_ونفريز": "setfit.trainer.Trainer.unfreeze",
    "سيتفيت_ترينير_ترينير_يفالوات": "setfit.trainer.Trainer.evaluate",
    "سيتفيت_ترينير_ديستيلاتيون_ديستيلاتيون_ترينير": "setfit.trainer_distillation.DistillationTrainer",
    "سيتفيت_ترينير_ديستيلاتيون_ديستيلاتيون_ترينير_ترين_كلاسيفير": "setfit.trainer_distillation.DistillationTrainer.train_classifier",
    "سيتفيت_ترينير_ديستيلاتيون_ديستيلاتيون_ترينير_جلب_داتاسيت": "setfit.trainer_distillation.DistillationTrainer.get_dataset",
    "سيتفيت_ترينير_ديستيلاتيون_ديستيلاتيون_ترينير_داتاسيت_إلى_باراميتيرس": "setfit.trainer_distillation.DistillationTrainer.dataset_to_parameters",
    "سيتفيت_ترينير_ديستيلاتيون_ديستيلاتيون_ضبط_فيت_ترينير": "setfit.trainer_distillation.DistillationSetFitTrainer",
    "سيتفيت_ترينير_ضبط_فيت_ترينير": "setfit.trainer.SetFitTrainer",
    "سيتفيت_ترينير_كولومن_مابينج_ميكسين": "setfit.trainer.ColumnMappingMixin",
    "سيتفيت_ترينينج_ارجس_ترينينج_ارجومينتس": "setfit.training_args.TrainingArguments",
    "سيتفيت_ترينينج_ارجس_ترينينج_ارجومينتس_إلى_جسون_نص": "setfit.training_args.TrainingArguments.to_json_string",
    "سيتفيت_ترينينج_ارجس_ترينينج_ارجومينتس_إلى_سانيتيزيد_قاموس": "setfit.training_args.TrainingArguments.to_sanitized_dict",
    "سيتفيت_ترينينج_ارجس_ترينينج_ارجومينتس_إلى_قاموس": "setfit.training_args.TrainingArguments.to_dict",
    "سيتفيت_ترينينج_ارجس_ترينينج_ارجومينتس_انسخ": "setfit.training_args.TrainingArguments.copy",
    "سيتفيت_ترينينج_ارجس_ترينينج_ارجومينتس_حدّث": "setfit.training_args.TrainingArguments.update",
    "سيتفيت_ترينينج_ارجس_ترينينج_ارجومينتس_ديستانك_متري": "setfit.training_args.TrainingArguments.distance_metric",
    "سيتفيت_ترينينج_ارجس_ترينينج_ارجومينتس_فروم_قاموس": "setfit.training_args.TrainingArguments.from_dict",
    "سيتفيت_تسجيل_أضف_هاندلير": "setfit.logging.add_handler",
    "سيتفيت_تسجيل_احذف_هاندلير": "setfit.logging.remove_handler",
    "سيتفيت_تسجيل_جلب_سجل_ليفيلس_قاموس": "setfit.logging.get_log_levels_dict",
    "سيتفيت_تسجيل_جلب_فيربوسيتي": "setfit.logging.get_verbosity",
    "سيتفيت_تسجيل_جلب_لوجير": "setfit.logging.get_logger",
    "سيتفيت_تسجيل_ديسابل_افتراضي_هاندلير": "setfit.logging.disable_default_handler",
    "سيتفيت_تسجيل_ديسابل_بروباجاتيون": "setfit.logging.disable_propagation",
    "سيتفيت_تسجيل_ديسابل_بروجريس_بار": "setfit.logging.disable_progress_bar",
    "سيتفيت_تسجيل_ريسيت_فورمات": "setfit.logging.reset_format",
    "سيتفيت_تسجيل_ضبط_فيربوسيتي": "setfit.logging.set_verbosity",
    "سيتفيت_تسجيل_ضبط_فيربوسيتي_خطأ": "setfit.logging.set_verbosity_error",
    "سيتفيت_تسجيل_ضبط_فيربوسيتي_ديبوج": "setfit.logging.set_verbosity_debug",
    "سيتفيت_تسجيل_ضبط_فيربوسيتي_معلومات": "setfit.logging.set_verbosity_info",
    "سيتفيت_تسجيل_ضبط_فيربوسيتي_وارنينج": "setfit.logging.set_verbosity_warning",
    "سيتفيت_تسجيل_هل_بروجريس_بار_ينابليد": "setfit.logging.is_progress_bar_enabled",
    "سيتفيت_تسجيل_وارنينج_ادفيك": "setfit.logging.warning_advice",
    "سيتفيت_تسجيل_يمبتي_تقدم": "setfit.logging.EmptyTqdm",
    "سيتفيت_تسجيل_ينابل_افتراضي_هاندلير": "setfit.logging.enable_default_handler",
    "سيتفيت_تسجيل_ينابل_بروباجاتيون": "setfit.logging.enable_propagation",
    "سيتفيت_تسجيل_ينابل_بروجريس_بار": "setfit.logging.enable_progress_bar",
    "سيتفيت_تسجيل_ينابل_يكسبليسيت_فورمات": "setfit.logging.enable_explicit_format",
    "سيتفيت_سامبلير_شوفل_توافيق": "setfit.sampler.shuffle_combinations",
    "سيتفيت_سامبلير_كونتراستيف_داتاسيت": "setfit.sampler.ContrastiveDataset",
    "سيتفيت_سامبلير_كونتراستيف_داتاسيت_جلب_بوسيتيف_أزواج": "setfit.sampler.ContrastiveDataset.get_positive_pairs",
    "سيتفيت_سامبلير_كونتراستيف_داتاسيت_جلب_نيجاتيف_أزواج": "setfit.sampler.ContrastiveDataset.get_negative_pairs",
    "سيتفيت_سامبلير_كونتراستيف_داتاسيت_جينيرات_أزواج": "setfit.sampler.ContrastiveDataset.generate_pairs",
    "سيتفيت_سامبلير_كونتراستيف_داتاسيت_جينيرات_مولتيلابيل_أزواج": "setfit.sampler.ContrastiveDataset.generate_multilabel_pairs",
    "سيتفيت_سامبلير_كونتراستيف_ديستيلاتيون_داتاسيت": "setfit.sampler.ContrastiveDistillationDataset",
    "سيتفيت_سامبلير_كونتراستيف_ديستيلاتيون_داتاسيت_جينيرات_أزواج": "setfit.sampler.ContrastiveDistillationDataset.generate_pairs",
    "سيتفيت_سبان_اسبيكت_يكستراكتور_اسبيكت_يكستراكتور": "setfit.span.aspect_extractor.AspectExtractor",
    "سيتفيت_سبان_اسبيكت_يكستراكتور_اسبيكت_يكستراكتور_جد_جراوبس": "setfit.span.aspect_extractor.AspectExtractor.find_groups",
    "سيتفيت_سبان_ترينير_ابسا_ترينير": "setfit.span.trainer.AbsaTrainer",
    "سيتفيت_سبان_ترينير_ابسا_ترينير_أضف_رد_نداء": "setfit.span.trainer.AbsaTrainer.add_callback",
    "سيتفيت_سبان_ترينير_ابسا_ترينير_احذف_رد_نداء": "setfit.span.trainer.AbsaTrainer.remove_callback",
    "سيتفيت_سبان_ترينير_ابسا_ترينير_اسحب_رد_نداء": "setfit.span.trainer.AbsaTrainer.pop_callback",
    "سيتفيت_سبان_ترينير_ابسا_ترينير_بريبروسيس_داتاسيت": "setfit.span.trainer.AbsaTrainer.preprocess_dataset",
    "سيتفيت_سبان_ترينير_ابسا_ترينير_بوش_إلى_هوب": "setfit.span.trainer.AbsaTrainer.push_to_hub",
    "سيتفيت_سبان_ترينير_ابسا_ترينير_ترين": "setfit.span.trainer.AbsaTrainer.train",
    "سيتفيت_سبان_ترينير_ابسا_ترينير_ترين_اسبيكت": "setfit.span.trainer.AbsaTrainer.train_aspect",
    "سيتفيت_سبان_ترينير_ابسا_ترينير_ترين_بولاريتي": "setfit.span.trainer.AbsaTrainer.train_polarity",
    "سيتفيت_سبان_ترينير_ابسا_ترينير_يفالوات": "setfit.span.trainer.AbsaTrainer.evaluate",
    "سيتفيت_سبان_موديلينج_ابسا_موديل": "setfit.span.modeling.AbsaModel",
    "سيتفيت_سبان_موديلينج_ابسا_موديل_إلى": "setfit.span.modeling.AbsaModel.to",
    "سيتفيت_سبان_موديلينج_ابسا_موديل_بريديكت": "setfit.span.modeling.AbsaModel.predict",
    "سيتفيت_سبان_موديلينج_ابسا_موديل_بريديكت_داتاسيت": "setfit.span.modeling.AbsaModel.predict_dataset",
    "سيتفيت_سبان_موديلينج_ابسا_موديل_بوش_إلى_هوب": "setfit.span.modeling.AbsaModel.push_to_hub",
    "سيتفيت_سبان_موديلينج_ابسا_موديل_جولد_اسبيكت_سبانس_إلى_اسبيكتس_قائمة": "setfit.span.modeling.AbsaModel.gold_aspect_spans_to_aspects_list",
    "سيتفيت_سبان_موديلينج_ابسا_موديل_ساف_بريترينيد": "setfit.span.modeling.AbsaModel.save_pretrained",
    "سيتفيت_سبان_موديلينج_ابسا_موديل_فروم_بريترينيد": "setfit.span.modeling.AbsaModel.from_pretrained",
    "سيتفيت_سبان_موديلينج_اسبيكت_موديل": "setfit.span.modeling.AspectModel",
    "سيتفيت_سبان_موديلينج_بولاريتي_موديل": "setfit.span.modeling.PolarityModel",
    "سيتفيت_سبان_موديلينج_سبان_ضبط_فيت_موديل": "setfit.span.modeling.SpanSetFitModel",
    "سيتفيت_سبان_موديلينج_سبان_ضبط_فيت_موديل_إنشاء_موديل_كارد": "setfit.span.modeling.SpanSetFitModel.create_model_card",
    "سيتفيت_سبان_موديلينج_سبان_ضبط_فيت_موديل_بريبيند_اسبيكتس": "setfit.span.modeling.SpanSetFitModel.prepend_aspects",
    "سيتفيت_لوسيس_سوب_كون_لوس": "setfit.losses.SupConLoss",
    "سيتفيت_لوسيس_سوب_كون_لوس_فوروارد": "setfit.losses.SupConLoss.forward",
    "سيتفيت_موديل_كارد_جينيرات_موديل_كارد": "setfit.model_card.generate_model_card",
    "سيتفيت_موديل_كارد_ضبط_فيت_موديل_كارد_بيانات": "setfit.model_card.SetFitModelCardData",
    "سيتفيت_موديل_كارد_ضبط_فيت_موديل_كارد_بيانات_إلى_قاموس": "setfit.model_card.SetFitModelCardData.to_dict",
    "سيتفيت_موديل_كارد_ضبط_فيت_موديل_كارد_بيانات_إلى_يامل": "setfit.model_card.SetFitModelCardData.to_yaml",
    "سيتفيت_موديل_كارد_ضبط_فيت_موديل_كارد_بيانات_بوست_ترينينج_يفال_ريسولتس": "setfit.model_card.SetFitModelCardData.post_training_eval_results",
    "سيتفيت_موديل_كارد_ضبط_فيت_موديل_كارد_بيانات_ريجيستير_موديل": "setfit.model_card.SetFitModelCardData.register_model",
    "سيتفيت_موديل_كارد_ضبط_فيت_موديل_كارد_بيانات_ضبط_بيست_موديل_ستيب": "setfit.model_card.SetFitModelCardData.set_best_model_step",
    "سيتفيت_موديل_كارد_ضبط_فيت_موديل_كارد_بيانات_ضبط_ترين_ضبط_ميتريكس": "setfit.model_card.SetFitModelCardData.set_train_set_metrics",
    "سيتفيت_موديل_كارد_ضبط_فيت_موديل_كارد_بيانات_ضبط_ست_يد": "setfit.model_card.SetFitModelCardData.set_st_id",
    "سيتفيت_موديل_كارد_ضبط_فيت_موديل_كارد_بيانات_ضبط_لابيل_يكسامبليس": "setfit.model_card.SetFitModelCardData.set_label_examples",
    "سيتفيت_موديل_كارد_ضبط_فيت_موديل_كارد_بيانات_ضبط_ويدجيت_يكسامبليس": "setfit.model_card.SetFitModelCardData.set_widget_examples",
    "سيتفيت_موديل_كارد_ضبط_فيت_موديل_كارد_بيانات_ينفير_داتاسيت_يد": "setfit.model_card.SetFitModelCardData.infer_dataset_id",
    "سيتفيت_موديل_كارد_ضبط_فيت_موديل_كارد_بيانات_ينفير_ست_يد": "setfit.model_card.SetFitModelCardData.infer_st_id",
    "سيتفيت_موديل_كارد_موديل_كارد_رد_نداء": "setfit.model_card.ModelCardCallback",
    "سيتفيت_موديل_كارد_موديل_كارد_رد_نداء_عند_ترين_بداية": "setfit.model_card.ModelCardCallback.on_train_begin",
    "سيتفيت_موديل_كارد_موديل_كارد_رد_نداء_عند_سجل": "setfit.model_card.ModelCardCallback.on_log",
    "سيتفيت_موديل_كارد_موديل_كارد_رد_نداء_عند_يفالوات": "setfit.model_card.ModelCardCallback.on_evaluate",
    "سيتفيت_موديل_كارد_موديل_كارد_رد_نداء_عند_ينيت_نهاية": "setfit.model_card.ModelCardCallback.on_init_end",
    "سيتفيت_موديل_كارد_هل_عند_هوجينجفاك": "setfit.model_card.is_on_huggingface",
    "سيتفيت_موديلينج_ضبط_فيت_رأس": "setfit.modeling.SetFitHead",
    "سيتفيت_موديلينج_ضبط_فيت_رأس_بريديكت": "setfit.modeling.SetFitHead.predict",
    "سيتفيت_موديلينج_ضبط_فيت_رأس_بريديكت_بروبا": "setfit.modeling.SetFitHead.predict_proba",
    "سيتفيت_موديلينج_ضبط_فيت_رأس_جلب_إعداد_قاموس": "setfit.modeling.SetFitHead.get_config_dict",
    "سيتفيت_موديلينج_ضبط_فيت_رأس_جلب_لوس_فن": "setfit.modeling.SetFitHead.get_loss_fn",
    "سيتفيت_موديلينج_ضبط_فيت_رأس_فوروارد": "setfit.modeling.SetFitHead.forward",
    "سيتفيت_موديلينج_ضبط_فيت_موديل": "setfit.modeling.SetFitModel",
    "سيتفيت_موديلينج_ضبط_فيت_موديل_إلى": "setfit.modeling.SetFitModel.to",
    "سيتفيت_موديلينج_ضبط_فيت_موديل_إنشاء_موديل_كارد": "setfit.modeling.SetFitModel.create_model_card",
    "سيتفيت_موديلينج_ضبط_فيت_موديل_بريديكت": "setfit.modeling.SetFitModel.predict",
    "سيتفيت_موديلينج_ضبط_فيت_موديل_بريديكت_بروبا": "setfit.modeling.SetFitModel.predict_proba",
    "سيتفيت_موديلينج_ضبط_فيت_موديل_جينيرات_موديل_كارد": "setfit.modeling.SetFitModel.generate_model_card",
    "سيتفيت_موديلينج_ضبط_فيت_موديل_ساف_بريترينيد": "setfit.modeling.SetFitModel.save_pretrained",
    "سيتفيت_موديلينج_ضبط_فيت_موديل_فريز": "setfit.modeling.SetFitModel.freeze",
    "سيتفيت_موديلينج_ضبط_فيت_موديل_فيت": "setfit.modeling.SetFitModel.fit",
    "سيتفيت_موديلينج_ضبط_فيت_موديل_ونفريز": "setfit.modeling.SetFitModel.unfreeze",
    "سيتفيت_موديلينج_ضبط_فيت_موديل_ينكود": "setfit.modeling.SetFitModel.encode",
    "سيتفيت_نوتيبوك_ضبط_فيت_نوتيبوك_بروجريس_رد_نداء": "setfit.notebook.SetFitNotebookProgressCallback",
    "سيتفيت_نوتيبوك_ضبط_فيت_نوتيبوك_بروجريس_رد_نداء_عند_سجل": "setfit.notebook.SetFitNotebookProgressCallback.on_log",
    "سيتفيت_نوتيبوك_ضبط_فيت_نوتيبوك_بروجريس_رد_نداء_عند_يفالوات": "setfit.notebook.SetFitNotebookProgressCallback.on_evaluate",
    "سيتفيت_وتيلس_افتراضي_هب_سباك_وبتونا": "setfit.utils.default_hp_space_optuna",
    "سيتفيت_وتيلس_بيست_شغّل": "setfit.utils.BestRun",
    "سيتفيت_وتيلس_بينتشمارك": "setfit.utils.Benchmark",
    "سيتفيت_وتيلس_بينتشمارك_برينت": "setfit.utils.Benchmark.print",
    "سيتفيت_وتيلس_بينتشمارك_تراك": "setfit.utils.Benchmark.track",
    "سيتفيت_وتيلس_بينتشمارك_سوماري": "setfit.utils.Benchmark.summary",
    "سيتفيت_وتيلس_حمّل_بيانات_سبليتس": "setfit.utils.load_data_splits",
    "سيتفيت_وتيلس_حمّل_بيانات_سبليتس_مولتيلابيل": "setfit.utils.load_data_splits_multilabel",
    "سيتفيت_وتيلس_ضبط_دوكسترينج": "setfit.utils.set_docstring",
    "سيتفيت_يكسبورتيرس_وتيلس_متوسط_بولينج": "setfit.exporters.utils.mean_pooling",
    "سيتفيت_ينتيجراتيونس_افتراضي_هب_سيرتش_باكيند": "setfit.integrations.default_hp_search_backend",
    "سيتفيت_ينتيجراتيونس_شغّل_هب_سيرتش_وبتونا": "setfit.integrations.run_hp_search_optuna",
    "سيتفيت_ينتيجراتيونس_هل_وبتونا_افيلابل": "setfit.integrations.is_optuna_available",
}

SETFIT_CONSTS = {
    "سيتفيت_بيانات_TYPE_تشيكينج": "setfit.data.TYPE_CHECKING",
    "سيتفيت_ترينير_TYPE_تشيكينج": "setfit.trainer.TYPE_CHECKING",
    "سيتفيت_ترينير_ديستيلاتيون_TYPE_تشيكينج": "setfit.trainer_distillation.TYPE_CHECKING",
    "سيتفيت_تسجيل_DEBUG": "setfit.logging.DEBUG",
    "سيتفيت_تسجيل_ERROR": "setfit.logging.ERROR",
    "سيتفيت_تسجيل_FATAL": "setfit.logging.FATAL",
    "سيتفيت_تسجيل_INFO": "setfit.logging.INFO",
    "سيتفيت_تسجيل_WARN": "setfit.logging.WARN",
    "سيتفيت_تسجيل_كريتيكال": "setfit.logging.CRITICAL",
    "سيتفيت_تسجيل_نوتسيت": "setfit.logging.NOTSET",
    "سيتفيت_تسجيل_وارنينج": "setfit.logging.WARNING",
    "سيتفيت_سبان_اسبيكت_يكستراكتور_TYPE_تشيكينج": "setfit.span.aspect_extractor.TYPE_CHECKING",
    "سيتفيت_سبان_ترينير_TYPE_تشيكينج": "setfit.span.trainer.TYPE_CHECKING",
    "سيتفيت_سبان_موديلينج_TYPE_تشيكينج": "setfit.span.modeling.TYPE_CHECKING",
    "سيتفيت_موديل_كارد_TYPE_تشيكينج": "setfit.model_card.TYPE_CHECKING",
    "سيتفيت_موديلينج_MODEL_HEAD_NAME": "setfit.modeling.MODEL_HEAD_NAME",
    "سيتفيت_موديلينج_إعداد_NAME": "setfit.modeling.CONFIG_NAME",
    "سيتفيت_وتيلس_SEC_TO_NS_SCALE": "setfit.utils.SEC_TO_NS_SCALE",
    "سيتفيت_ينتيجراتيونس_TYPE_تشيكينج": "setfit.integrations.TYPE_CHECKING",
}

IMPORT_MODULES = ['setfit', 'setfit.data', 'setfit.exporters.utils', 'setfit.integrations', 'setfit.logging', 'setfit.losses', 'setfit.model_card', 'setfit.modeling', 'setfit.notebook', 'setfit.sampler', 'setfit.span.aspect_extractor', 'setfit.span.modeling', 'setfit.span.trainer', 'setfit.trainer', 'setfit.trainer_distillation', 'setfit.training_args', 'setfit.utils']
IMPORT_CHECK = r"(?<![\w.])(?:setfit)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SETFIT_HELP = [
    "# setfit - مكتبة setfit للغة APL",
]

_SETFIT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _setfit_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SETFIT_CONSTS:
        return SETFIT_CONSTS[word]
    if word in SETFIT_FUNCS:
        return SETFIT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SETFIT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SETFIT_TOKEN.sub(_setfit_replace, text)
