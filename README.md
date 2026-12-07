# مكتبة valohai_yaml للغة APL

مكتبة valohai_yaml للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `valohai_yaml`.

## التثبيت

```
عمار مكتبة تحميل valohai_yaml
```

أو من داخل مشروعك:

```apl
استورد valohai_yaml
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `valohai_yaml`، فلازم تكون متسطبة:

```
pip install valohai-yaml
```

## الكلمات اللي بتضيفها

**206 عنصراً عربياً** (الدوال: 177، الثوابت: 29).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فالوهي_يامل_بارسينج_بارس` | `valohai_yaml.parsing.parse` | دالة |
| `فالوهي_يامل_بيبيلينيس_كونفيرسيون_ابلي_تاسك_بلويبرينت` | `valohai_yaml.pipelines.conversion.apply_task_blueprint` | دالة |
| `فالوهي_يامل_بيبيلينيس_كونفيرسيون_بيبيلين_كونفيرتير` | `valohai_yaml.pipelines.conversion.PipelineConverter` | دالة |
| `فالوهي_يامل_بيبيلينيس_كونفيرسيون_بيبيلين_كونفيرتير_كونفيرت_باراميتير` | `valohai_yaml.pipelines.conversion.PipelineConverter.convert_parameter` | دالة |
| `فالوهي_يامل_بيبيلينيس_كونفيرسيون_بيبيلين_كونفيرتير_كونفيرت_بيبيلين` | `valohai_yaml.pipelines.conversion.PipelineConverter.convert_pipeline` | دالة |
| `فالوهي_يامل_بيبيلينيس_كونفيرسيون_بيبيلين_كونفيرتير_كونفيرت_ديبلويمينت_نود` | `valohai_yaml.pipelines.conversion.PipelineConverter.convert_deployment_node` | دالة |
| `فالوهي_يامل_بيبيلينيس_كونفيرسيون_بيبيلين_كونفيرتير_كونفيرت_نود` | `valohai_yaml.pipelines.conversion.PipelineConverter.convert_node` | دالة |
| `فالوهي_يامل_بيبيلينيس_كونفيرسيون_بيبيلين_كونفيرتير_كونفيرت_يكسبريسيون` | `valohai_yaml.pipelines.conversion.PipelineConverter.convert_expression` | دالة |
| `فالوهي_يامل_بيبيلينيس_كونفيرسيون_بيبيلين_كونفيرتير_كونفيرت_يكسيكوتيونليك_نود` | `valohai_yaml.pipelines.conversion.PipelineConverter.convert_executionlike_node` | دالة |
| `فالوهي_يامل_بيبيلينيس_كونفيرسيون_جلب_ريموت_ستيب_تيمبلات_بيانات` | `valohai_yaml.pipelines.conversion.get_remote_step_template_data` | دالة |
| `فالوهي_يامل_بيبيلينيس_كونفيرسيون_جلب_لوكال_ستيب_تيمبلات_بيانات` | `valohai_yaml.pipelines.conversion.get_local_step_template_data` | دالة |
| `فالوهي_يامل_بيبيلينيس_كونفيرسيون_فاريانت_يكسبريسيون` | `valohai_yaml.pipelines.conversion.VariantExpression` | دالة |
| `فالوهي_يامل_بيبيلينيس_كونفيرسيون_فيناليز_تيمبلات_بيانات` | `valohai_yaml.pipelines.conversion.finalize_template_data` | دالة |
| `فالوهي_يامل_بيبيلينيس_كونفيرسيون_كونفيرتيد_بيبيلين` | `valohai_yaml.pipelines.conversion.ConvertedPipeline` | دالة |
| `فالوهي_يامل_فاليداتيون_جلب_جسون_ستشيما` | `valohai_yaml.validation.get_json_schema` | دالة |
| `فالوهي_يامل_فاليداتيون_فاليدات` | `valohai_yaml.validation.validate` | دالة |
| `فالوهي_يامل_كوماندس_اربط_كوماند` | `valohai_yaml.commands.join_command` | دالة |
| `فالوهي_يامل_كوماندس_بويلد_كوماند` | `valohai_yaml.commands.build_command` | دالة |
| `فالوهي_يامل_كوماندس_كوت_مولتيبل` | `valohai_yaml.commands.quote_multiple` | دالة |
| `فالوهي_يامل_كوماندس_كوماند_ينتيربولاتيون_وارنينج` | `valohai_yaml.commands.CommandInterpolationWarning` | دالة |
| `فالوهي_يامل_لينت_لينت` | `valohai_yaml.lint.lint` | دالة |
| `فالوهي_يامل_لينت_لينت_ملف` | `valohai_yaml.lint.lint_file` | دالة |
| `فالوهي_يامل_لينت_لينت_نتيجة` | `valohai_yaml.lint.LintResult` | دالة |
| `فالوهي_يامل_لينت_لينت_نتيجة_أضف_خطأ` | `valohai_yaml.lint.LintResult.add_error` | دالة |
| `فالوهي_يامل_لينت_لينت_نتيجة_أضف_هينت` | `valohai_yaml.lint.LintResult.add_hint` | دالة |
| `فالوهي_يامل_لينت_لينت_نتيجة_أضف_وارنينج` | `valohai_yaml.lint.LintResult.add_warning` | دالة |
| `فالوهي_يامل_لينت_لينت_نتيجة_هل_فاليد` | `valohai_yaml.lint.LintResult.is_valid` | دالة |
| `فالوهي_يامل_وبجس_أساس_عنصر` | `valohai_yaml.objs.base.Item` | دالة |
| `فالوهي_يامل_وبجس_أساس_عنصر_افتراضي_ميرج` | `valohai_yaml.objs.base.Item.default_merge` | دالة |
| `فالوهي_يامل_وبجس_أساس_عنصر_بارس` | `valohai_yaml.objs.base.Item.parse` | دالة |
| `فالوهي_يامل_وبجس_أساس_عنصر_جلب_بيانات` | `valohai_yaml.objs.base.Item.get_data` | دالة |
| `فالوهي_يامل_وبجس_أساس_عنصر_سيرياليز` | `valohai_yaml.objs.base.Item.serialize` | دالة |
| `فالوهي_يامل_وبجس_أساس_عنصر_لينت` | `valohai_yaml.objs.base.Item.lint` | دالة |
| `فالوهي_يامل_وبجس_أساس_عنصر_ميرج_ويث` | `valohai_yaml.objs.base.Item.merge_with` | دالة |
| `فالوهي_يامل_وبجس_إعداد_إعداد` | `valohai_yaml.objs.config.Config` | دالة |
| `فالوهي_يامل_وبجس_إعداد_إعداد_افتراضي_ميرج` | `valohai_yaml.objs.config.Config.default_merge` | دالة |
| `فالوهي_يامل_وبجس_إعداد_إعداد_بارس` | `valohai_yaml.objs.config.Config.parse` | دالة |
| `فالوهي_يامل_وبجس_إعداد_إعداد_جلب_توب_ليفيل_بارسيرس` | `valohai_yaml.objs.config.Config.get_top_level_parsers` | دالة |
| `فالوهي_يامل_وبجس_إعداد_إعداد_جلب_ستيب_حسب` | `valohai_yaml.objs.config.Config.get_step_by` | دالة |
| `فالوهي_يامل_وبجس_إعداد_إعداد_سيرياليز` | `valohai_yaml.objs.config.Config.serialize` | دالة |
| `فالوهي_يامل_وبجس_إعداد_إعداد_لينت` | `valohai_yaml.objs.config.Config.lint` | دالة |
| `فالوهي_يامل_وبجس_باراميتير_باراميتير` | `valohai_yaml.objs.parameter.Parameter` | دالة |
| `فالوهي_يامل_وبجس_باراميتير_باراميتير_بارس` | `valohai_yaml.objs.parameter.Parameter.parse` | دالة |
| `فالوهي_يامل_وبجس_باراميتير_باراميتير_جلب_بيانات` | `valohai_yaml.objs.parameter.Parameter.get_data` | دالة |
| `فالوهي_يامل_وبجس_باراميتير_باراميتير_فاليدات` | `valohai_yaml.objs.parameter.Parameter.validate` | دالة |
| `فالوهي_يامل_وبجس_باراميتير_باراميتير_فورمات_كلي` | `valohai_yaml.objs.parameter.Parameter.format_cli` | دالة |
| `فالوهي_يامل_وبجس_باراميتير_باراميتير_لينت` | `valohai_yaml.objs.parameter.Parameter.lint` | دالة |
| `فالوهي_يامل_وبجس_باراميتير_طبّق_باراميتير_طبّق` | `valohai_yaml.objs.parameter_map.ParameterMap` | دالة |
| `فالوهي_يامل_وبجس_باراميتير_طبّق_باراميتير_طبّق_بويلد_باراميتير_حسب_اسم` | `valohai_yaml.objs.parameter_map.ParameterMap.build_parameter_by_name` | دالة |
| `فالوهي_يامل_وبجس_باراميتير_طبّق_باراميتير_طبّق_بويلد_باراميتيرس` | `valohai_yaml.objs.parameter_map.ParameterMap.build_parameters` | دالة |
| `فالوهي_يامل_وبجس_باراميتير_مولتيبل_نمط` | `valohai_yaml.objs.parameter.MultipleMode` | دالة |
| `فالوهي_يامل_وبجس_باراميتير_مولتيبل_نمط_كاست` | `valohai_yaml.objs.parameter.MultipleMode.cast` | دالة |
| `فالوهي_يامل_وبجس_باراميتير_ويدجيت_باراميتير_ويدجيت` | `valohai_yaml.objs.parameter_widget.ParameterWidget` | دالة |
| `فالوهي_يامل_وبجس_باراميتير_ويدجيت_باراميتير_ويدجيت_بارس` | `valohai_yaml.objs.parameter_widget.ParameterWidget.parse` | دالة |
| `فالوهي_يامل_وبجس_باراميتير_ويدجيت_باراميتير_ويدجيت_سيرياليز` | `valohai_yaml.objs.parameter_widget.ParameterWidget.serialize` | دالة |
| `فالوهي_يامل_وبجس_بيبيلينيس_بيبيلين_باراميتير_بيبيلين_باراميتير` | `valohai_yaml.objs.pipelines.pipeline_parameter.PipelineParameter` | دالة |
| `فالوهي_يامل_وبجس_بيبيلينيس_بيبيلين_باراميتير_بيبيلين_باراميتير_بارس` | `valohai_yaml.objs.pipelines.pipeline_parameter.PipelineParameter.parse` | دالة |
| `فالوهي_يامل_وبجس_بيبيلينيس_بيبيلين_باراميتير_بيبيلين_باراميتير_لينت` | `valohai_yaml.objs.pipelines.pipeline_parameter.PipelineParameter.lint` | دالة |
| `فالوهي_يامل_وبجس_بيبيلينيس_بيبيلين_بيبيلين` | `valohai_yaml.objs.pipelines.pipeline.Pipeline` | دالة |
| `فالوهي_يامل_وبجس_بيبيلينيس_بيبيلين_بيبيلين_افتراضي_ميرج` | `valohai_yaml.objs.pipelines.pipeline.Pipeline.default_merge` | دالة |
| `فالوهي_يامل_وبجس_بيبيلينيس_بيبيلين_بيبيلين_بارس` | `valohai_yaml.objs.pipelines.pipeline.Pipeline.parse` | دالة |
| `فالوهي_يامل_وبجس_بيبيلينيس_بيبيلين_بيبيلين_جلب_بيانات` | `valohai_yaml.objs.pipelines.pipeline.Pipeline.get_data` | دالة |
| `فالوهي_يامل_وبجس_بيبيلينيس_بيبيلين_بيبيلين_جلب_نود_حسب` | `valohai_yaml.objs.pipelines.pipeline.Pipeline.get_node_by` | دالة |
| `فالوهي_يامل_وبجس_بيبيلينيس_بيبيلين_بيبيلين_لينت` | `valohai_yaml.objs.pipelines.pipeline.Pipeline.lint` | دالة |
| `فالوهي_يامل_وبجس_بيبيلينيس_تاسك_نود_تاسك_نود` | `valohai_yaml.objs.pipelines.task_node.TaskNode` | دالة |
| `فالوهي_يامل_وبجس_بيبيلينيس_تاسك_نود_تاسك_نود_جلب_باراميتير_ديفاولتس` | `valohai_yaml.objs.pipelines.task_node.TaskNode.get_parameter_defaults` | دالة |
| `فالوهي_يامل_وبجس_بيبيلينيس_تاسك_نود_تاسك_نود_سيرياليز` | `valohai_yaml.objs.pipelines.task_node.TaskNode.serialize` | دالة |
| `فالوهي_يامل_وبجس_بيبيلينيس_تاسك_نود_تاسك_نود_لينت` | `valohai_yaml.objs.pipelines.task_node.TaskNode.lint` | دالة |
| `فالوهي_يامل_وبجس_بيبيلينيس_ديبلويمينت_نود_ديبلويمينت_نود` | `valohai_yaml.objs.pipelines.deployment_node.DeploymentNode` | دالة |
| `فالوهي_يامل_وبجس_بيبيلينيس_ديبلويمينت_نود_ديبلويمينت_نود_لينت` | `valohai_yaml.objs.pipelines.deployment_node.DeploymentNode.lint` | دالة |
| `فالوهي_يامل_وبجس_بيبيلينيس_فاليداتيون_لينت_تاسك_ريفيرينك` | `valohai_yaml.objs.pipelines.validation.lint_task_reference` | دالة |
| `فالوهي_يامل_وبجس_بيبيلينيس_فاليداتيون_لينت_ستيب_ريفيرينك` | `valohai_yaml.objs.pipelines.validation.lint_step_reference` | دالة |
| `فالوهي_يامل_وبجس_بيبيلينيس_نود_اكتيون_نود_اكتيون` | `valohai_yaml.objs.pipelines.node_action.NodeAction` | دالة |
| `فالوهي_يامل_وبجس_بيبيلينيس_نود_اكتيون_نود_اكتيون_بارس` | `valohai_yaml.objs.pipelines.node_action.NodeAction.parse` | دالة |
| `فالوهي_يامل_وبجس_بيبيلينيس_نود_اكتيون_نود_اكتيون_جلب_بيانات` | `valohai_yaml.objs.pipelines.node_action.NodeAction.get_data` | دالة |
| `فالوهي_يامل_وبجس_بيبيلينيس_نود_اكتيون_نود_اكتيون_لينت` | `valohai_yaml.objs.pipelines.node_action.NodeAction.lint` | دالة |
| `فالوهي_يامل_وبجس_بيبيلينيس_نود_خطأ_اكتيون` | `valohai_yaml.objs.pipelines.node.ErrorAction` | دالة |
| `فالوهي_يامل_وبجس_بيبيلينيس_نود_خطأ_اكتيون_كاست` | `valohai_yaml.objs.pipelines.node.ErrorAction.cast` | دالة |
| `فالوهي_يامل_وبجس_بيبيلينيس_نود_نود` | `valohai_yaml.objs.pipelines.node.Node` | دالة |
| `فالوهي_يامل_وبجس_بيبيلينيس_نود_نود_بارس_كواليفينج` | `valohai_yaml.objs.pipelines.node.Node.parse_qualifying` | دالة |
| `فالوهي_يامل_وبجس_بيبيلينيس_نود_نود_جلب_بيانات` | `valohai_yaml.objs.pipelines.node.Node.get_data` | دالة |
| `فالوهي_يامل_وبجس_بيبيلينيس_نود_نود_سيرياليز` | `valohai_yaml.objs.pipelines.node.Node.serialize` | دالة |
| `فالوهي_يامل_وبجس_بيبيلينيس_نود_نود_لينت` | `valohai_yaml.objs.pipelines.node.Node.lint` | دالة |
| `فالوهي_يامل_وبجس_بيبيلينيس_وفيريد_وفيريد` | `valohai_yaml.objs.pipelines.override.Override` | دالة |
| `فالوهي_يامل_وبجس_بيبيلينيس_وفيريد_وفيريد_بارس` | `valohai_yaml.objs.pipelines.override.Override.parse` | دالة |
| `فالوهي_يامل_وبجس_بيبيلينيس_وفيريد_وفيريد_سيرياليز` | `valohai_yaml.objs.pipelines.override.Override.serialize` | دالة |
| `فالوهي_يامل_وبجس_بيبيلينيس_وفيريد_وفيريد_سيرياليز_إلى_تيمبلات` | `valohai_yaml.objs.pipelines.override.Override.serialize_to_template` | دالة |
| `فالوهي_يامل_وبجس_بيبيلينيس_وفيريد_وفيريد_لينت` | `valohai_yaml.objs.pipelines.override.Override.lint` | دالة |
| `فالوهي_يامل_وبجس_بيبيلينيس_وفيريد_وفيريد_ميرج_ويث_ستيب` | `valohai_yaml.objs.pipelines.override.Override.merge_with_step` | دالة |
| `فالوهي_يامل_وبجس_بيبيلينيس_يدج_ميرج_نمط_يدج_ميرج_نمط` | `valohai_yaml.objs.pipelines.edge_merge_mode.EdgeMergeMode` | دالة |
| `فالوهي_يامل_وبجس_بيبيلينيس_يدج_ميرج_نمط_يدج_ميرج_نمط_كاست` | `valohai_yaml.objs.pipelines.edge_merge_mode.EdgeMergeMode.cast` | دالة |
| `فالوهي_يامل_وبجس_بيبيلينيس_يدج_يدج` | `valohai_yaml.objs.pipelines.edge.Edge` | دالة |
| `فالوهي_يامل_وبجس_بيبيلينيس_يدج_يدج_بارس` | `valohai_yaml.objs.pipelines.edge.Edge.parse` | دالة |
| `فالوهي_يامل_وبجس_بيبيلينيس_يدج_يدج_جلب_بيانات` | `valohai_yaml.objs.pipelines.edge.Edge.get_data` | دالة |
| `فالوهي_يامل_وبجس_بيبيلينيس_يدج_يدج_جلب_يكسبانديد` | `valohai_yaml.objs.pipelines.edge.Edge.get_expanded` | دالة |
| `فالوهي_يامل_وبجس_بيبيلينيس_يدج_يدج_لينت` | `valohai_yaml.objs.pipelines.edge.Edge.lint` | دالة |
| `فالوهي_يامل_وبجس_بيبيلينيس_يكسيكوتيون_نود_يكسيكوتيون_نود` | `valohai_yaml.objs.pipelines.execution_node.ExecutionNode` | دالة |
| `فالوهي_يامل_وبجس_بيبيلينيس_يكسيكوتيون_نود_يكسيكوتيون_نود_جلب_باراميتير_ديفاولتس` | `valohai_yaml.objs.pipelines.execution_node.ExecutionNode.get_parameter_defaults` | دالة |
| `فالوهي_يامل_وبجس_بيبيلينيس_يكسيكوتيون_نود_يكسيكوتيون_نود_سيرياليز` | `valohai_yaml.objs.pipelines.execution_node.ExecutionNode.serialize` | دالة |
| `فالوهي_يامل_وبجس_بيبيلينيس_يكسيكوتيون_نود_يكسيكوتيون_نود_لينت` | `valohai_yaml.objs.pipelines.execution_node.ExecutionNode.lint` | دالة |
| `فالوهي_يامل_وبجس_تاسك_تاسك` | `valohai_yaml.objs.task.Task` | دالة |
| `فالوهي_يامل_وبجس_تاسك_تاسك_بارس` | `valohai_yaml.objs.task.Task.parse` | دالة |
| `فالوهي_يامل_وبجس_تاسك_تاسك_جلب_بيانات` | `valohai_yaml.objs.task.Task.get_data` | دالة |
| `فالوهي_يامل_وبجس_تاسك_تاسك_سيرياليز_إلى_تيمبلات` | `valohai_yaml.objs.task.Task.serialize_to_template` | دالة |
| `فالوهي_يامل_وبجس_تاسك_تاسك_عند_تشيلد_خطأ` | `valohai_yaml.objs.task.TaskOnChildError` | دالة |
| `فالوهي_يامل_وبجس_تاسك_تاسك_عند_تشيلد_خطأ_كاست` | `valohai_yaml.objs.task.TaskOnChildError.cast` | دالة |
| `فالوهي_يامل_وبجس_تاسك_تاسك_لينت` | `valohai_yaml.objs.task.Task.lint` | دالة |
| `فالوهي_يامل_وبجس_تاسك_تاسك_نوع` | `valohai_yaml.objs.task.TaskType` | دالة |
| `فالوهي_يامل_وبجس_تاسك_تاسك_نوع_كاست` | `valohai_yaml.objs.task.TaskType.cast` | دالة |
| `فالوهي_يامل_وبجس_ديبلويمينت_ديبلويمينت` | `valohai_yaml.objs.deployment.Deployment` | دالة |
| `فالوهي_يامل_وبجس_ديبلويمينت_ديبلويمينت_لينت` | `valohai_yaml.objs.deployment.Deployment.lint` | دالة |
| `فالوهي_يامل_وبجس_ستيب_بارس_كومون_ستيب_بروبيرتيس` | `valohai_yaml.objs.step.parse_common_step_properties` | دالة |
| `فالوهي_يامل_وبجس_ستيب_ستيب` | `valohai_yaml.objs.step.Step` | دالة |
| `فالوهي_يامل_وبجس_ستيب_ستيب_افتراضي_ميرج` | `valohai_yaml.objs.step.Step.default_merge` | دالة |
| `فالوهي_يامل_وبجس_ستيب_ستيب_بارس` | `valohai_yaml.objs.step.Step.parse` | دالة |
| `فالوهي_يامل_وبجس_ستيب_ستيب_بويلد_كوماند` | `valohai_yaml.objs.step.Step.build_command` | دالة |
| `فالوهي_يامل_وبجس_ستيب_ستيب_جلب_باراميتير_ديفاولتس` | `valohai_yaml.objs.step.Step.get_parameter_defaults` | دالة |
| `فالوهي_يامل_وبجس_ستيب_ستيب_سيرياليز` | `valohai_yaml.objs.step.Step.serialize` | دالة |
| `فالوهي_يامل_وبجس_ستيب_ستيب_لينت` | `valohai_yaml.objs.step.Step.lint` | دالة |
| `فالوهي_يامل_وبجس_فاريانت_باراميتير_فاريانت_باراميتير` | `valohai_yaml.objs.variant_parameter.VariantParameter` | دالة |
| `فالوهي_يامل_وبجس_فاريانت_باراميتير_فاريانت_باراميتير_ستيل` | `valohai_yaml.objs.variant_parameter.VariantParameterStyle` | دالة |
| `فالوهي_يامل_وبجس_فاريانت_باراميتير_فاريانت_باراميتير_ستيل_كاست` | `valohai_yaml.objs.variant_parameter.VariantParameterStyle.cast` | دالة |
| `فالوهي_يامل_وبجس_ماونت_ماونت` | `valohai_yaml.objs.mount.Mount` | دالة |
| `فالوهي_يامل_وبجس_ماونت_ماونت_بارس` | `valohai_yaml.objs.mount.Mount.parse` | دالة |
| `فالوهي_يامل_وبجس_ماونت_ماونت_جلب_بيانات` | `valohai_yaml.objs.mount.Mount.get_data` | دالة |
| `فالوهي_يامل_وبجس_ملف_ملف` | `valohai_yaml.objs.file.File` | دالة |
| `فالوهي_يامل_وبجس_ملف_ملف_جلب_بيانات` | `valohai_yaml.objs.file.File.get_data` | دالة |
| `فالوهي_يامل_وبجس_وتيلس_استهلك_اري_من` | `valohai_yaml.objs.utils.consume_array_of` | دالة |
| `فالوهي_يامل_وبجس_وتيلس_تشيك_نوع_اند_ديكتيفي` | `valohai_yaml.objs.utils.check_type_and_dictify` | دالة |
| `فالوهي_يامل_وبجس_وتيلس_تشيك_نوع_اند_ليستيفي` | `valohai_yaml.objs.utils.check_type_and_listify` | دالة |
| `فالوهي_يامل_وبجس_وتيلس_سيرياليز_ينتو` | `valohai_yaml.objs.utils.serialize_into` | دالة |
| `فالوهي_يامل_وبجس_وركلود_ريساورسيس_ريساورك_CPU` | `valohai_yaml.objs.workload_resources.ResourceCPU` | دالة |
| `فالوهي_يامل_وبجس_وركلود_ريساورسيس_ريساورك_CPU_جلب_بيانات` | `valohai_yaml.objs.workload_resources.ResourceCPU.get_data` | دالة |
| `فالوهي_يامل_وبجس_وركلود_ريساورسيس_ريساورك_ديفيسيس` | `valohai_yaml.objs.workload_resources.ResourceDevices` | دالة |
| `فالوهي_يامل_وبجس_وركلود_ريساورسيس_ريساورك_ديفيسيس_بارس` | `valohai_yaml.objs.workload_resources.ResourceDevices.parse` | دالة |
| `فالوهي_يامل_وبجس_وركلود_ريساورسيس_ريساورك_ديفيسيس_جلب_بيانات_ور_لاشيء` | `valohai_yaml.objs.workload_resources.ResourceDevices.get_data_or_none` | دالة |
| `فالوهي_يامل_وبجس_وركلود_ريساورسيس_ريساورك_ميموري` | `valohai_yaml.objs.workload_resources.ResourceMemory` | دالة |
| `فالوهي_يامل_وبجس_وركلود_ريساورسيس_ريساورك_ميموري_جلب_بيانات` | `valohai_yaml.objs.workload_resources.ResourceMemory.get_data` | دالة |
| `فالوهي_يامل_وبجس_وركلود_ريساورسيس_وركلود_ريساورسيس` | `valohai_yaml.objs.workload_resources.WorkloadResources` | دالة |
| `فالوهي_يامل_وبجس_وركلود_ريساورسيس_وركلود_ريساورسيس_بارس` | `valohai_yaml.objs.workload_resources.WorkloadResources.parse` | دالة |
| `فالوهي_يامل_وبجس_وركلود_ريساورسيس_وركلود_ريساورسيس_جلب_بيانات` | `valohai_yaml.objs.workload_resources.WorkloadResources.get_data` | دالة |
| `فالوهي_يامل_وبجس_وركلود_ريساورسيس_وركلود_ريساورك_عنصر` | `valohai_yaml.objs.workload_resources.WorkloadResourceItem` | دالة |
| `فالوهي_يامل_وبجس_وركلود_ريساورسيس_وركلود_ريساورك_عنصر_جلب_بيانات_ور_لاشيء` | `valohai_yaml.objs.workload_resources.WorkloadResourceItem.get_data_or_none` | دالة |
| `فالوهي_يامل_وبجس_ينبوت_دونلود_ينتينت` | `valohai_yaml.objs.input.DownloadIntent` | دالة |
| `فالوهي_يامل_وبجس_ينبوت_دونلود_ينتينت_كاست` | `valohai_yaml.objs.input.DownloadIntent.cast` | دالة |
| `فالوهي_يامل_وبجس_ينبوت_كيب_ديريكتوريس` | `valohai_yaml.objs.input.KeepDirectories` | دالة |
| `فالوهي_يامل_وبجس_ينبوت_كيب_ديريكتوريس_كاست` | `valohai_yaml.objs.input.KeepDirectories.cast` | دالة |
| `فالوهي_يامل_وبجس_ينبوت_ينبوت` | `valohai_yaml.objs.input.Input` | دالة |
| `فالوهي_يامل_وبجس_ينبوت_ينبوت_جلب_بيانات` | `valohai_yaml.objs.input.Input.get_data` | دالة |
| `فالوهي_يامل_وبجس_يندبوينت_يندبوينت` | `valohai_yaml.objs.endpoint.Endpoint` | دالة |
| `فالوهي_يامل_وبجس_يندبوينت_يندبوينت_بارس` | `valohai_yaml.objs.endpoint.Endpoint.parse` | دالة |
| `فالوهي_يامل_وبجس_يندبوينت_يندبوينت_لينت` | `valohai_yaml.objs.endpoint.Endpoint.lint` | دالة |
| `فالوهي_يامل_وبجس_ينفيرونمينت_فاريابل_ينفيرونمينت_فاريابل` | `valohai_yaml.objs.environment_variable.EnvironmentVariable` | دالة |
| `فالوهي_يامل_وتيلس_اقرأ_يامل` | `valohai_yaml.utils.read_yaml` | دالة |
| `فالوهي_يامل_وتيلس_تيرمينال_ستيل` | `valohai_yaml.utils.terminal.style` | دالة |
| `فالوهي_يامل_وتيلس_تيرمينال_نوب_ستيل` | `valohai_yaml.utils.terminal.noop_style` | دالة |
| `فالوهي_يامل_وتيلس_دوراتيون_بارس_دوراتيون` | `valohai_yaml.utils.duration.parse_duration` | دالة |
| `فالوهي_يامل_وتيلس_دوراتيون_بارس_دوراتيون_نص` | `valohai_yaml.utils.duration.parse_duration_string` | دالة |
| `فالوهي_يامل_وتيلس_سناك_كاس_مفاتيح` | `valohai_yaml.utils.snake_case_keys` | دالة |
| `فالوهي_يامل_وتيلس_فيرسيون_جلب_كورينت_فيرسيون` | `valohai_yaml.utils.version.get_current_version` | دالة |
| `فالوهي_يامل_وتيلس_ليستيفي` | `valohai_yaml.utils.listify` | دالة |
| `فالوهي_يامل_وتيلس_لينت_لينت_يتيرابليس` | `valohai_yaml.utils.lint.lint_iterables` | دالة |
| `فالوهي_يامل_وتيلس_لينت_لينت_يكسبريسيون` | `valohai_yaml.utils.lint.lint_expression` | دالة |
| `فالوهي_يامل_وتيلس_ماركدون_دوك_أنواع_ديفينيتيون` | `valohai_yaml.utils.markdown_doc.types.Definition` | دالة |
| `فالوهي_يامل_وتيلس_ماركدون_دوك_بارسيرس_بارس_توب_ليفيل_عنصر_ريفس` | `valohai_yaml.utils.markdown_doc.parsers.parse_top_level_item_refs` | دالة |
| `فالوهي_يامل_وتيلس_ماركدون_دوك_بارسيرس_بارس_ديفينيتيون` | `valohai_yaml.utils.markdown_doc.parsers.parse_definition` | دالة |
| `فالوهي_يامل_وتيلس_ماركدون_دوك_بارسيرس_بارس_ديفينيتيونس` | `valohai_yaml.utils.markdown_doc.parsers.parse_definitions` | دالة |
| `فالوهي_يامل_وتيلس_ماركدون_دوك_دوك_جينيراتور_جينيرات_ستشيما_دوك` | `valohai_yaml.utils.markdown_doc.doc_generator.generate_schema_doc` | دالة |
| `فالوهي_يامل_وتيلس_ماركدون_دوك_فورماتيرس_فورمات_بروبيرتي` | `valohai_yaml.utils.markdown_doc.formatters.format_property` | دالة |
| `فالوهي_يامل_وتيلس_ماركدون_دوك_فورماتيرس_فورمات_دوك_كونتينت` | `valohai_yaml.utils.markdown_doc.formatters.format_doc_content` | دالة |
| `فالوهي_يامل_وتيلس_ميرج_ميرج_ديكتس` | `valohai_yaml.utils.merge.merge_dicts` | دالة |
| `فالوهي_يامل_وتيلس_ميرج_ميرج_سيمبل` | `valohai_yaml.utils.merge.merge_simple` | دالة |
| `فالوهي_يامل_وتيلس_نود_سوكيت_وتيلس_جلب_سوكيت_نص` | `valohai_yaml.utils.node_socket_utils.get_socket_str` | دالة |
| `فالوهي_يامل_وتيلس_نود_سوكيت_وتيلس_قسّم_سوكيت_نص` | `valohai_yaml.utils.node_socket_utils.split_socket_str` | دالة |
| `فالوهي_يامل_يكسكس_فاليداتيون_خطأ` | `valohai_yaml.excs.ValidationError` | دالة |
| `فالوهي_يامل_يكسكس_فاليداتيون_يرورس` | `valohai_yaml.excs.ValidationErrors` | دالة |
| `فالوهي_يامل_يكسكس_ينفاليد_نوع` | `valohai_yaml.excs.InvalidType` | دالة |
| `فالوهي_يامل_كوماندس_TYPE_تشيكينج` | `valohai_yaml.commands.TYPE_CHECKING` | ثابت |
| `فالوهي_يامل_لينت_TYPE_تشيكينج` | `valohai_yaml.lint.TYPE_CHECKING` | ثابت |
| `فالوهي_يامل_وبجس_أساس_TYPE_تشيكينج` | `valohai_yaml.objs.base.TYPE_CHECKING` | ثابت |
| `فالوهي_يامل_وبجس_إعداد_TYPE_تشيكينج` | `valohai_yaml.objs.config.TYPE_CHECKING` | ثابت |
| `فالوهي_يامل_وبجس_باراميتير_TYPE_تشيكينج` | `valohai_yaml.objs.parameter.TYPE_CHECKING` | ثابت |
| `فالوهي_يامل_وبجس_باراميتير_طبّق_TYPE_تشيكينج` | `valohai_yaml.objs.parameter_map.TYPE_CHECKING` | ثابت |
| `فالوهي_يامل_وبجس_باراميتير_ويدجيت_TYPE_تشيكينج` | `valohai_yaml.objs.parameter_widget.TYPE_CHECKING` | ثابت |
| `فالوهي_يامل_وبجس_بيبيلينيس_بيبيلين_TYPE_تشيكينج` | `valohai_yaml.objs.pipelines.pipeline.TYPE_CHECKING` | ثابت |
| `فالوهي_يامل_وبجس_بيبيلينيس_بيبيلين_باراميتير_TYPE_تشيكينج` | `valohai_yaml.objs.pipelines.pipeline_parameter.TYPE_CHECKING` | ثابت |
| `فالوهي_يامل_وبجس_بيبيلينيس_تاسك_نود_TYPE_تشيكينج` | `valohai_yaml.objs.pipelines.task_node.TYPE_CHECKING` | ثابت |
| `فالوهي_يامل_وبجس_بيبيلينيس_ديبلويمينت_نود_TYPE_تشيكينج` | `valohai_yaml.objs.pipelines.deployment_node.TYPE_CHECKING` | ثابت |
| `فالوهي_يامل_وبجس_بيبيلينيس_فاليداتيون_TYPE_تشيكينج` | `valohai_yaml.objs.pipelines.validation.TYPE_CHECKING` | ثابت |
| `فالوهي_يامل_وبجس_بيبيلينيس_نود_TYPE_تشيكينج` | `valohai_yaml.objs.pipelines.node.TYPE_CHECKING` | ثابت |
| `فالوهي_يامل_وبجس_بيبيلينيس_نود_اكتيون_TYPE_تشيكينج` | `valohai_yaml.objs.pipelines.node_action.TYPE_CHECKING` | ثابت |
| `فالوهي_يامل_وبجس_بيبيلينيس_وفيريد_TYPE_تشيكينج` | `valohai_yaml.objs.pipelines.override.TYPE_CHECKING` | ثابت |
| `فالوهي_يامل_وبجس_بيبيلينيس_يدج_TYPE_تشيكينج` | `valohai_yaml.objs.pipelines.edge.TYPE_CHECKING` | ثابت |
| `فالوهي_يامل_وبجس_بيبيلينيس_يكسيكوتيون_نود_TYPE_تشيكينج` | `valohai_yaml.objs.pipelines.execution_node.TYPE_CHECKING` | ثابت |
| `فالوهي_يامل_وبجس_تاسك_TYPE_تشيكينج` | `valohai_yaml.objs.task.TYPE_CHECKING` | ثابت |
| `فالوهي_يامل_وبجس_ديبلويمينت_TYPE_تشيكينج` | `valohai_yaml.objs.deployment.TYPE_CHECKING` | ثابت |
| `فالوهي_يامل_وبجس_ستيب_TYPE_تشيكينج` | `valohai_yaml.objs.step.TYPE_CHECKING` | ثابت |
| `فالوهي_يامل_وبجس_ماونت_TYPE_تشيكينج` | `valohai_yaml.objs.mount.TYPE_CHECKING` | ثابت |
| `فالوهي_يامل_وبجس_ملف_TYPE_تشيكينج` | `valohai_yaml.objs.file.TYPE_CHECKING` | ثابت |
| `فالوهي_يامل_وبجس_وتيلس_TYPE_تشيكينج` | `valohai_yaml.objs.utils.TYPE_CHECKING` | ثابت |
| `فالوهي_يامل_وبجس_وركلود_ريساورسيس_TYPE_تشيكينج` | `valohai_yaml.objs.workload_resources.TYPE_CHECKING` | ثابت |
| `فالوهي_يامل_وبجس_ينبوت_TYPE_تشيكينج` | `valohai_yaml.objs.input.TYPE_CHECKING` | ثابت |
| `فالوهي_يامل_وبجس_يندبوينت_TYPE_تشيكينج` | `valohai_yaml.objs.endpoint.TYPE_CHECKING` | ثابت |
| `فالوهي_يامل_وتيلس_TYPE_تشيكينج` | `valohai_yaml.utils.TYPE_CHECKING` | ثابت |
| `فالوهي_يامل_وتيلس_لينت_TYPE_تشيكينج` | `valohai_yaml.utils.lint.TYPE_CHECKING` | ثابت |
| `فالوهي_يامل_وتيلس_ماركدون_دوك_فورماتيرس_TYPE_تشيكينج` | `valohai_yaml.utils.markdown_doc.formatters.TYPE_CHECKING` | ثابت |
