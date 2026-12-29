Last updated: 2026-12-07

# مكتبة setfit للغة APL

مكتبة setfit للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `setfit`.

## التثبيت

```
عمار مكتبة تحميل setfit
```

أو من داخل مشروعك:

```apl
استورد setfit
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `setfit`، فلازم تكون متسطبة:

```
pip install setfit
```

## الكلمات اللي بتضيفها

**171 عنصراً عربياً** (الدوال: 152، الثوابت: 19).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سيتفيت_بيانات_إنشاء_سامبليس` | `setfit.data.create_samples` | دالة |
| `سيتفيت_بيانات_إنشاء_سامبليس_مولتيلابيل` | `setfit.data.create_samples_multilabel` | دالة |
| `سيتفيت_بيانات_إنشاء_فيوشوت_سبليتس` | `setfit.data.create_fewshot_splits` | دالة |
| `سيتفيت_بيانات_إنشاء_فيوشوت_سبليتس_مولتيلابيل` | `setfit.data.create_fewshot_splits_multilabel` | دالة |
| `سيتفيت_بيانات_جلب_تيمبلاتيد_داتاسيت` | `setfit.data.get_templated_dataset` | دالة |
| `سيتفيت_بيانات_جلب_كانديدات_لابيلس` | `setfit.data.get_candidate_labels` | دالة |
| `سيتفيت_بيانات_ضبط_فيت_داتاسيت` | `setfit.data.SetFitDataset` | دالة |
| `سيتفيت_بيانات_ضبط_فيت_داتاسيت_كولات_فن` | `setfit.data.SetFitDataset.collate_fn` | دالة |
| `سيتفيت_بيانات_عينة_داتاسيت` | `setfit.data.sample_dataset` | دالة |
| `سيتفيت_ترينير_BC_سينتينك_ترانسفورميرس_ترينير` | `setfit.trainer.BCSentenceTransformersTrainer` | دالة |
| `سيتفيت_ترينير_BC_سينتينك_ترانسفورميرس_ترينير_أضف_موديل_كارد_رد_نداء` | `setfit.trainer.BCSentenceTransformersTrainer.add_model_card_callback` | دالة |
| `سيتفيت_ترينير_BC_سينتينك_ترانسفورميرس_ترينير_سجل` | `setfit.trainer.BCSentenceTransformersTrainer.log` | دالة |
| `سيتفيت_ترينير_BC_سينتينك_ترانسفورميرس_ترينير_يفالوات` | `setfit.trainer.BCSentenceTransformersTrainer.evaluate` | دالة |
| `سيتفيت_ترينير_ترينير` | `setfit.trainer.Trainer` | دالة |
| `سيتفيت_ترينير_ترينير_أضف_رد_نداء` | `setfit.trainer.Trainer.add_callback` | دالة |
| `سيتفيت_ترينير_ترينير_ابلي_هيبيرباراميتيرس` | `setfit.trainer.Trainer.apply_hyperparameters` | دالة |
| `سيتفيت_ترينير_ترينير_احذف_رد_نداء` | `setfit.trainer.Trainer.remove_callback` | دالة |
| `سيتفيت_ترينير_ترينير_استدعاء_موديل_ينيت` | `setfit.trainer.Trainer.call_model_init` | دالة |
| `سيتفيت_ترينير_ترينير_اسحب_رد_نداء` | `setfit.trainer.Trainer.pop_callback` | دالة |
| `سيتفيت_ترينير_ترينير_بوش_إلى_هوب` | `setfit.trainer.Trainer.push_to_hub` | دالة |
| `سيتفيت_ترينير_ترينير_ترين` | `setfit.trainer.Trainer.train` | دالة |
| `سيتفيت_ترينير_ترينير_ترين_كلاسيفير` | `setfit.trainer.Trainer.train_classifier` | دالة |
| `سيتفيت_ترينير_ترينير_ترين_يمبيدينجس` | `setfit.trainer.Trainer.train_embeddings` | دالة |
| `سيتفيت_ترينير_ترينير_جلب_داتاسيت` | `setfit.trainer.Trainer.get_dataset` | دالة |
| `سيتفيت_ترينير_ترينير_داتاسيت_إلى_باراميتيرس` | `setfit.trainer.Trainer.dataset_to_parameters` | دالة |
| `سيتفيت_ترينير_ترينير_فريز` | `setfit.trainer.Trainer.freeze` | دالة |
| `سيتفيت_ترينير_ترينير_هيبيرباراميتير_سيرتش` | `setfit.trainer.Trainer.hyperparameter_search` | دالة |
| `سيتفيت_ترينير_ترينير_ونفريز` | `setfit.trainer.Trainer.unfreeze` | دالة |
| `سيتفيت_ترينير_ترينير_يفالوات` | `setfit.trainer.Trainer.evaluate` | دالة |
| `سيتفيت_ترينير_ديستيلاتيون_ديستيلاتيون_ترينير` | `setfit.trainer_distillation.DistillationTrainer` | دالة |
| `سيتفيت_ترينير_ديستيلاتيون_ديستيلاتيون_ترينير_ترين_كلاسيفير` | `setfit.trainer_distillation.DistillationTrainer.train_classifier` | دالة |
| `سيتفيت_ترينير_ديستيلاتيون_ديستيلاتيون_ترينير_جلب_داتاسيت` | `setfit.trainer_distillation.DistillationTrainer.get_dataset` | دالة |
| `سيتفيت_ترينير_ديستيلاتيون_ديستيلاتيون_ترينير_داتاسيت_إلى_باراميتيرس` | `setfit.trainer_distillation.DistillationTrainer.dataset_to_parameters` | دالة |
| `سيتفيت_ترينير_ديستيلاتيون_ديستيلاتيون_ضبط_فيت_ترينير` | `setfit.trainer_distillation.DistillationSetFitTrainer` | دالة |
| `سيتفيت_ترينير_ضبط_فيت_ترينير` | `setfit.trainer.SetFitTrainer` | دالة |
| `سيتفيت_ترينير_كولومن_مابينج_ميكسين` | `setfit.trainer.ColumnMappingMixin` | دالة |
| `سيتفيت_ترينينج_ارجس_ترينينج_ارجومينتس` | `setfit.training_args.TrainingArguments` | دالة |
| `سيتفيت_ترينينج_ارجس_ترينينج_ارجومينتس_إلى_جسون_نص` | `setfit.training_args.TrainingArguments.to_json_string` | دالة |
| `سيتفيت_ترينينج_ارجس_ترينينج_ارجومينتس_إلى_سانيتيزيد_قاموس` | `setfit.training_args.TrainingArguments.to_sanitized_dict` | دالة |
| `سيتفيت_ترينينج_ارجس_ترينينج_ارجومينتس_إلى_قاموس` | `setfit.training_args.TrainingArguments.to_dict` | دالة |
| `سيتفيت_ترينينج_ارجس_ترينينج_ارجومينتس_انسخ` | `setfit.training_args.TrainingArguments.copy` | دالة |
| `سيتفيت_ترينينج_ارجس_ترينينج_ارجومينتس_حدّث` | `setfit.training_args.TrainingArguments.update` | دالة |
| `سيتفيت_ترينينج_ارجس_ترينينج_ارجومينتس_ديستانك_متري` | `setfit.training_args.TrainingArguments.distance_metric` | دالة |
| `سيتفيت_ترينينج_ارجس_ترينينج_ارجومينتس_فروم_قاموس` | `setfit.training_args.TrainingArguments.from_dict` | دالة |
| `سيتفيت_تسجيل_أضف_هاندلير` | `setfit.logging.add_handler` | دالة |
| `سيتفيت_تسجيل_احذف_هاندلير` | `setfit.logging.remove_handler` | دالة |
| `سيتفيت_تسجيل_جلب_سجل_ليفيلس_قاموس` | `setfit.logging.get_log_levels_dict` | دالة |
| `سيتفيت_تسجيل_جلب_فيربوسيتي` | `setfit.logging.get_verbosity` | دالة |
| `سيتفيت_تسجيل_جلب_لوجير` | `setfit.logging.get_logger` | دالة |
| `سيتفيت_تسجيل_ديسابل_افتراضي_هاندلير` | `setfit.logging.disable_default_handler` | دالة |
| `سيتفيت_تسجيل_ديسابل_بروباجاتيون` | `setfit.logging.disable_propagation` | دالة |
| `سيتفيت_تسجيل_ديسابل_بروجريس_بار` | `setfit.logging.disable_progress_bar` | دالة |
| `سيتفيت_تسجيل_ريسيت_فورمات` | `setfit.logging.reset_format` | دالة |
| `سيتفيت_تسجيل_ضبط_فيربوسيتي` | `setfit.logging.set_verbosity` | دالة |
| `سيتفيت_تسجيل_ضبط_فيربوسيتي_خطأ` | `setfit.logging.set_verbosity_error` | دالة |
| `سيتفيت_تسجيل_ضبط_فيربوسيتي_ديبوج` | `setfit.logging.set_verbosity_debug` | دالة |
| `سيتفيت_تسجيل_ضبط_فيربوسيتي_معلومات` | `setfit.logging.set_verbosity_info` | دالة |
| `سيتفيت_تسجيل_ضبط_فيربوسيتي_وارنينج` | `setfit.logging.set_verbosity_warning` | دالة |
| `سيتفيت_تسجيل_هل_بروجريس_بار_ينابليد` | `setfit.logging.is_progress_bar_enabled` | دالة |
| `سيتفيت_تسجيل_وارنينج_ادفيك` | `setfit.logging.warning_advice` | دالة |
| `سيتفيت_تسجيل_يمبتي_تقدم` | `setfit.logging.EmptyTqdm` | دالة |
| `سيتفيت_تسجيل_ينابل_افتراضي_هاندلير` | `setfit.logging.enable_default_handler` | دالة |
| `سيتفيت_تسجيل_ينابل_بروباجاتيون` | `setfit.logging.enable_propagation` | دالة |
| `سيتفيت_تسجيل_ينابل_بروجريس_بار` | `setfit.logging.enable_progress_bar` | دالة |
| `سيتفيت_تسجيل_ينابل_يكسبليسيت_فورمات` | `setfit.logging.enable_explicit_format` | دالة |
| `سيتفيت_سامبلير_شوفل_توافيق` | `setfit.sampler.shuffle_combinations` | دالة |
| `سيتفيت_سامبلير_كونتراستيف_داتاسيت` | `setfit.sampler.ContrastiveDataset` | دالة |
| `سيتفيت_سامبلير_كونتراستيف_داتاسيت_جلب_بوسيتيف_أزواج` | `setfit.sampler.ContrastiveDataset.get_positive_pairs` | دالة |
| `سيتفيت_سامبلير_كونتراستيف_داتاسيت_جلب_نيجاتيف_أزواج` | `setfit.sampler.ContrastiveDataset.get_negative_pairs` | دالة |
| `سيتفيت_سامبلير_كونتراستيف_داتاسيت_جينيرات_أزواج` | `setfit.sampler.ContrastiveDataset.generate_pairs` | دالة |
| `سيتفيت_سامبلير_كونتراستيف_داتاسيت_جينيرات_مولتيلابيل_أزواج` | `setfit.sampler.ContrastiveDataset.generate_multilabel_pairs` | دالة |
| `سيتفيت_سامبلير_كونتراستيف_ديستيلاتيون_داتاسيت` | `setfit.sampler.ContrastiveDistillationDataset` | دالة |
| `سيتفيت_سامبلير_كونتراستيف_ديستيلاتيون_داتاسيت_جينيرات_أزواج` | `setfit.sampler.ContrastiveDistillationDataset.generate_pairs` | دالة |
| `سيتفيت_سبان_اسبيكت_يكستراكتور_اسبيكت_يكستراكتور` | `setfit.span.aspect_extractor.AspectExtractor` | دالة |
| `سيتفيت_سبان_اسبيكت_يكستراكتور_اسبيكت_يكستراكتور_جد_جراوبس` | `setfit.span.aspect_extractor.AspectExtractor.find_groups` | دالة |
| `سيتفيت_سبان_ترينير_ابسا_ترينير` | `setfit.span.trainer.AbsaTrainer` | دالة |
| `سيتفيت_سبان_ترينير_ابسا_ترينير_أضف_رد_نداء` | `setfit.span.trainer.AbsaTrainer.add_callback` | دالة |
| `سيتفيت_سبان_ترينير_ابسا_ترينير_احذف_رد_نداء` | `setfit.span.trainer.AbsaTrainer.remove_callback` | دالة |
| `سيتفيت_سبان_ترينير_ابسا_ترينير_اسحب_رد_نداء` | `setfit.span.trainer.AbsaTrainer.pop_callback` | دالة |
| `سيتفيت_سبان_ترينير_ابسا_ترينير_بريبروسيس_داتاسيت` | `setfit.span.trainer.AbsaTrainer.preprocess_dataset` | دالة |
| `سيتفيت_سبان_ترينير_ابسا_ترينير_بوش_إلى_هوب` | `setfit.span.trainer.AbsaTrainer.push_to_hub` | دالة |
| `سيتفيت_سبان_ترينير_ابسا_ترينير_ترين` | `setfit.span.trainer.AbsaTrainer.train` | دالة |
| `سيتفيت_سبان_ترينير_ابسا_ترينير_ترين_اسبيكت` | `setfit.span.trainer.AbsaTrainer.train_aspect` | دالة |
| `سيتفيت_سبان_ترينير_ابسا_ترينير_ترين_بولاريتي` | `setfit.span.trainer.AbsaTrainer.train_polarity` | دالة |
| `سيتفيت_سبان_ترينير_ابسا_ترينير_يفالوات` | `setfit.span.trainer.AbsaTrainer.evaluate` | دالة |
| `سيتفيت_سبان_موديلينج_ابسا_موديل` | `setfit.span.modeling.AbsaModel` | دالة |
| `سيتفيت_سبان_موديلينج_ابسا_موديل_إلى` | `setfit.span.modeling.AbsaModel.to` | دالة |
| `سيتفيت_سبان_موديلينج_ابسا_موديل_بريديكت` | `setfit.span.modeling.AbsaModel.predict` | دالة |
| `سيتفيت_سبان_موديلينج_ابسا_موديل_بريديكت_داتاسيت` | `setfit.span.modeling.AbsaModel.predict_dataset` | دالة |
| `سيتفيت_سبان_موديلينج_ابسا_موديل_بوش_إلى_هوب` | `setfit.span.modeling.AbsaModel.push_to_hub` | دالة |
| `سيتفيت_سبان_موديلينج_ابسا_موديل_جولد_اسبيكت_سبانس_إلى_اسبيكتس_قائمة` | `setfit.span.modeling.AbsaModel.gold_aspect_spans_to_aspects_list` | دالة |
| `سيتفيت_سبان_موديلينج_ابسا_موديل_ساف_بريترينيد` | `setfit.span.modeling.AbsaModel.save_pretrained` | دالة |
| `سيتفيت_سبان_موديلينج_ابسا_موديل_فروم_بريترينيد` | `setfit.span.modeling.AbsaModel.from_pretrained` | دالة |
| `سيتفيت_سبان_موديلينج_اسبيكت_موديل` | `setfit.span.modeling.AspectModel` | دالة |
| `سيتفيت_سبان_موديلينج_بولاريتي_موديل` | `setfit.span.modeling.PolarityModel` | دالة |
| `سيتفيت_سبان_موديلينج_سبان_ضبط_فيت_موديل` | `setfit.span.modeling.SpanSetFitModel` | دالة |
| `سيتفيت_سبان_موديلينج_سبان_ضبط_فيت_موديل_إنشاء_موديل_كارد` | `setfit.span.modeling.SpanSetFitModel.create_model_card` | دالة |
| `سيتفيت_سبان_موديلينج_سبان_ضبط_فيت_موديل_بريبيند_اسبيكتس` | `setfit.span.modeling.SpanSetFitModel.prepend_aspects` | دالة |
| `سيتفيت_لوسيس_سوب_كون_لوس` | `setfit.losses.SupConLoss` | دالة |
| `سيتفيت_لوسيس_سوب_كون_لوس_فوروارد` | `setfit.losses.SupConLoss.forward` | دالة |
| `سيتفيت_موديل_كارد_جينيرات_موديل_كارد` | `setfit.model_card.generate_model_card` | دالة |
| `سيتفيت_موديل_كارد_ضبط_فيت_موديل_كارد_بيانات` | `setfit.model_card.SetFitModelCardData` | دالة |
| `سيتفيت_موديل_كارد_ضبط_فيت_موديل_كارد_بيانات_إلى_قاموس` | `setfit.model_card.SetFitModelCardData.to_dict` | دالة |
| `سيتفيت_موديل_كارد_ضبط_فيت_موديل_كارد_بيانات_إلى_يامل` | `setfit.model_card.SetFitModelCardData.to_yaml` | دالة |
| `سيتفيت_موديل_كارد_ضبط_فيت_موديل_كارد_بيانات_بوست_ترينينج_يفال_ريسولتس` | `setfit.model_card.SetFitModelCardData.post_training_eval_results` | دالة |
| `سيتفيت_موديل_كارد_ضبط_فيت_موديل_كارد_بيانات_ريجيستير_موديل` | `setfit.model_card.SetFitModelCardData.register_model` | دالة |
| `سيتفيت_موديل_كارد_ضبط_فيت_موديل_كارد_بيانات_ضبط_بيست_موديل_ستيب` | `setfit.model_card.SetFitModelCardData.set_best_model_step` | دالة |
| `سيتفيت_موديل_كارد_ضبط_فيت_موديل_كارد_بيانات_ضبط_ترين_ضبط_ميتريكس` | `setfit.model_card.SetFitModelCardData.set_train_set_metrics` | دالة |
| `سيتفيت_موديل_كارد_ضبط_فيت_موديل_كارد_بيانات_ضبط_ست_يد` | `setfit.model_card.SetFitModelCardData.set_st_id` | دالة |
| `سيتفيت_موديل_كارد_ضبط_فيت_موديل_كارد_بيانات_ضبط_لابيل_يكسامبليس` | `setfit.model_card.SetFitModelCardData.set_label_examples` | دالة |
| `سيتفيت_موديل_كارد_ضبط_فيت_موديل_كارد_بيانات_ضبط_ويدجيت_يكسامبليس` | `setfit.model_card.SetFitModelCardData.set_widget_examples` | دالة |
| `سيتفيت_موديل_كارد_ضبط_فيت_موديل_كارد_بيانات_ينفير_داتاسيت_يد` | `setfit.model_card.SetFitModelCardData.infer_dataset_id` | دالة |
| `سيتفيت_موديل_كارد_ضبط_فيت_موديل_كارد_بيانات_ينفير_ست_يد` | `setfit.model_card.SetFitModelCardData.infer_st_id` | دالة |
| `سيتفيت_موديل_كارد_موديل_كارد_رد_نداء` | `setfit.model_card.ModelCardCallback` | دالة |
| `سيتفيت_موديل_كارد_موديل_كارد_رد_نداء_عند_ترين_بداية` | `setfit.model_card.ModelCardCallback.on_train_begin` | دالة |
| `سيتفيت_موديل_كارد_موديل_كارد_رد_نداء_عند_سجل` | `setfit.model_card.ModelCardCallback.on_log` | دالة |
| `سيتفيت_موديل_كارد_موديل_كارد_رد_نداء_عند_يفالوات` | `setfit.model_card.ModelCardCallback.on_evaluate` | دالة |
| `سيتفيت_موديل_كارد_موديل_كارد_رد_نداء_عند_ينيت_نهاية` | `setfit.model_card.ModelCardCallback.on_init_end` | دالة |
| `سيتفيت_موديل_كارد_هل_عند_هوجينجفاك` | `setfit.model_card.is_on_huggingface` | دالة |
| `سيتفيت_موديلينج_ضبط_فيت_رأس` | `setfit.modeling.SetFitHead` | دالة |
| `سيتفيت_موديلينج_ضبط_فيت_رأس_بريديكت` | `setfit.modeling.SetFitHead.predict` | دالة |
| `سيتفيت_موديلينج_ضبط_فيت_رأس_بريديكت_بروبا` | `setfit.modeling.SetFitHead.predict_proba` | دالة |
| `سيتفيت_موديلينج_ضبط_فيت_رأس_جلب_إعداد_قاموس` | `setfit.modeling.SetFitHead.get_config_dict` | دالة |
| `سيتفيت_موديلينج_ضبط_فيت_رأس_جلب_لوس_فن` | `setfit.modeling.SetFitHead.get_loss_fn` | دالة |
| `سيتفيت_موديلينج_ضبط_فيت_رأس_فوروارد` | `setfit.modeling.SetFitHead.forward` | دالة |
| `سيتفيت_موديلينج_ضبط_فيت_موديل` | `setfit.modeling.SetFitModel` | دالة |
| `سيتفيت_موديلينج_ضبط_فيت_موديل_إلى` | `setfit.modeling.SetFitModel.to` | دالة |
| `سيتفيت_موديلينج_ضبط_فيت_موديل_إنشاء_موديل_كارد` | `setfit.modeling.SetFitModel.create_model_card` | دالة |
| `سيتفيت_موديلينج_ضبط_فيت_موديل_بريديكت` | `setfit.modeling.SetFitModel.predict` | دالة |
| `سيتفيت_موديلينج_ضبط_فيت_موديل_بريديكت_بروبا` | `setfit.modeling.SetFitModel.predict_proba` | دالة |
| `سيتفيت_موديلينج_ضبط_فيت_موديل_جينيرات_موديل_كارد` | `setfit.modeling.SetFitModel.generate_model_card` | دالة |
| `سيتفيت_موديلينج_ضبط_فيت_موديل_ساف_بريترينيد` | `setfit.modeling.SetFitModel.save_pretrained` | دالة |
| `سيتفيت_موديلينج_ضبط_فيت_موديل_فريز` | `setfit.modeling.SetFitModel.freeze` | دالة |
| `سيتفيت_موديلينج_ضبط_فيت_موديل_فيت` | `setfit.modeling.SetFitModel.fit` | دالة |
| `سيتفيت_موديلينج_ضبط_فيت_موديل_ونفريز` | `setfit.modeling.SetFitModel.unfreeze` | دالة |
| `سيتفيت_موديلينج_ضبط_فيت_موديل_ينكود` | `setfit.modeling.SetFitModel.encode` | دالة |
| `سيتفيت_نوتيبوك_ضبط_فيت_نوتيبوك_بروجريس_رد_نداء` | `setfit.notebook.SetFitNotebookProgressCallback` | دالة |
| `سيتفيت_نوتيبوك_ضبط_فيت_نوتيبوك_بروجريس_رد_نداء_عند_سجل` | `setfit.notebook.SetFitNotebookProgressCallback.on_log` | دالة |
| `سيتفيت_نوتيبوك_ضبط_فيت_نوتيبوك_بروجريس_رد_نداء_عند_يفالوات` | `setfit.notebook.SetFitNotebookProgressCallback.on_evaluate` | دالة |
| `سيتفيت_وتيلس_افتراضي_هب_سباك_وبتونا` | `setfit.utils.default_hp_space_optuna` | دالة |
| `سيتفيت_وتيلس_بيست_شغّل` | `setfit.utils.BestRun` | دالة |
| `سيتفيت_وتيلس_بينتشمارك` | `setfit.utils.Benchmark` | دالة |
| `سيتفيت_وتيلس_بينتشمارك_برينت` | `setfit.utils.Benchmark.print` | دالة |
| `سيتفيت_وتيلس_بينتشمارك_تراك` | `setfit.utils.Benchmark.track` | دالة |
| `سيتفيت_وتيلس_بينتشمارك_سوماري` | `setfit.utils.Benchmark.summary` | دالة |
| `سيتفيت_وتيلس_حمّل_بيانات_سبليتس` | `setfit.utils.load_data_splits` | دالة |
| `سيتفيت_وتيلس_حمّل_بيانات_سبليتس_مولتيلابيل` | `setfit.utils.load_data_splits_multilabel` | دالة |
| `سيتفيت_وتيلس_ضبط_دوكسترينج` | `setfit.utils.set_docstring` | دالة |
| `سيتفيت_يكسبورتيرس_وتيلس_متوسط_بولينج` | `setfit.exporters.utils.mean_pooling` | دالة |
| `سيتفيت_ينتيجراتيونس_افتراضي_هب_سيرتش_باكيند` | `setfit.integrations.default_hp_search_backend` | دالة |
| `سيتفيت_ينتيجراتيونس_شغّل_هب_سيرتش_وبتونا` | `setfit.integrations.run_hp_search_optuna` | دالة |
| `سيتفيت_ينتيجراتيونس_هل_وبتونا_افيلابل` | `setfit.integrations.is_optuna_available` | دالة |
| `سيتفيت_بيانات_TYPE_تشيكينج` | `setfit.data.TYPE_CHECKING` | ثابت |
| `سيتفيت_ترينير_TYPE_تشيكينج` | `setfit.trainer.TYPE_CHECKING` | ثابت |
| `سيتفيت_ترينير_ديستيلاتيون_TYPE_تشيكينج` | `setfit.trainer_distillation.TYPE_CHECKING` | ثابت |
| `سيتفيت_تسجيل_DEBUG` | `setfit.logging.DEBUG` | ثابت |
| `سيتفيت_تسجيل_ERROR` | `setfit.logging.ERROR` | ثابت |
| `سيتفيت_تسجيل_FATAL` | `setfit.logging.FATAL` | ثابت |
| `سيتفيت_تسجيل_INFO` | `setfit.logging.INFO` | ثابت |
| `سيتفيت_تسجيل_WARN` | `setfit.logging.WARN` | ثابت |
| `سيتفيت_تسجيل_كريتيكال` | `setfit.logging.CRITICAL` | ثابت |
| `سيتفيت_تسجيل_نوتسيت` | `setfit.logging.NOTSET` | ثابت |
| `سيتفيت_تسجيل_وارنينج` | `setfit.logging.WARNING` | ثابت |
| `سيتفيت_سبان_اسبيكت_يكستراكتور_TYPE_تشيكينج` | `setfit.span.aspect_extractor.TYPE_CHECKING` | ثابت |
| `سيتفيت_سبان_ترينير_TYPE_تشيكينج` | `setfit.span.trainer.TYPE_CHECKING` | ثابت |
| `سيتفيت_سبان_موديلينج_TYPE_تشيكينج` | `setfit.span.modeling.TYPE_CHECKING` | ثابت |
| `سيتفيت_موديل_كارد_TYPE_تشيكينج` | `setfit.model_card.TYPE_CHECKING` | ثابت |
| `سيتفيت_موديلينج_MODEL_HEAD_NAME` | `setfit.modeling.MODEL_HEAD_NAME` | ثابت |
| `سيتفيت_موديلينج_إعداد_NAME` | `setfit.modeling.CONFIG_NAME` | ثابت |
| `سيتفيت_وتيلس_SEC_TO_NS_SCALE` | `setfit.utils.SEC_TO_NS_SCALE` | ثابت |
| `سيتفيت_ينتيجراتيونس_TYPE_تشيكينج` | `setfit.integrations.TYPE_CHECKING` | ثابت |
