"""مولّد تلقائياً — مكتبة valohai_yaml لـ APL.

مكتبة valohai_yaml للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية valohai_yaml، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

VALOHAI_YAML_FUNCS = {
    "فالوهي_يامل_بارسينج_بارس": "valohai_yaml.parsing.parse",
    "فالوهي_يامل_بيبيلينيس_كونفيرسيون_ابلي_تاسك_بلويبرينت": "valohai_yaml.pipelines.conversion.apply_task_blueprint",
    "فالوهي_يامل_بيبيلينيس_كونفيرسيون_بيبيلين_كونفيرتير": "valohai_yaml.pipelines.conversion.PipelineConverter",
    "فالوهي_يامل_بيبيلينيس_كونفيرسيون_بيبيلين_كونفيرتير_كونفيرت_باراميتير": "valohai_yaml.pipelines.conversion.PipelineConverter.convert_parameter",
    "فالوهي_يامل_بيبيلينيس_كونفيرسيون_بيبيلين_كونفيرتير_كونفيرت_بيبيلين": "valohai_yaml.pipelines.conversion.PipelineConverter.convert_pipeline",
    "فالوهي_يامل_بيبيلينيس_كونفيرسيون_بيبيلين_كونفيرتير_كونفيرت_ديبلويمينت_نود": "valohai_yaml.pipelines.conversion.PipelineConverter.convert_deployment_node",
    "فالوهي_يامل_بيبيلينيس_كونفيرسيون_بيبيلين_كونفيرتير_كونفيرت_نود": "valohai_yaml.pipelines.conversion.PipelineConverter.convert_node",
    "فالوهي_يامل_بيبيلينيس_كونفيرسيون_بيبيلين_كونفيرتير_كونفيرت_يكسبريسيون": "valohai_yaml.pipelines.conversion.PipelineConverter.convert_expression",
    "فالوهي_يامل_بيبيلينيس_كونفيرسيون_بيبيلين_كونفيرتير_كونفيرت_يكسيكوتيونليك_نود": "valohai_yaml.pipelines.conversion.PipelineConverter.convert_executionlike_node",
    "فالوهي_يامل_بيبيلينيس_كونفيرسيون_جلب_ريموت_ستيب_تيمبلات_بيانات": "valohai_yaml.pipelines.conversion.get_remote_step_template_data",
    "فالوهي_يامل_بيبيلينيس_كونفيرسيون_جلب_لوكال_ستيب_تيمبلات_بيانات": "valohai_yaml.pipelines.conversion.get_local_step_template_data",
    "فالوهي_يامل_بيبيلينيس_كونفيرسيون_فاريانت_يكسبريسيون": "valohai_yaml.pipelines.conversion.VariantExpression",
    "فالوهي_يامل_بيبيلينيس_كونفيرسيون_فيناليز_تيمبلات_بيانات": "valohai_yaml.pipelines.conversion.finalize_template_data",
    "فالوهي_يامل_بيبيلينيس_كونفيرسيون_كونفيرتيد_بيبيلين": "valohai_yaml.pipelines.conversion.ConvertedPipeline",
    "فالوهي_يامل_فاليداتيون_جلب_جسون_ستشيما": "valohai_yaml.validation.get_json_schema",
    "فالوهي_يامل_فاليداتيون_فاليدات": "valohai_yaml.validation.validate",
    "فالوهي_يامل_كوماندس_اربط_كوماند": "valohai_yaml.commands.join_command",
    "فالوهي_يامل_كوماندس_بويلد_كوماند": "valohai_yaml.commands.build_command",
    "فالوهي_يامل_كوماندس_كوت_مولتيبل": "valohai_yaml.commands.quote_multiple",
    "فالوهي_يامل_كوماندس_كوماند_ينتيربولاتيون_وارنينج": "valohai_yaml.commands.CommandInterpolationWarning",
    "فالوهي_يامل_لينت_لينت": "valohai_yaml.lint.lint",
    "فالوهي_يامل_لينت_لينت_ملف": "valohai_yaml.lint.lint_file",
    "فالوهي_يامل_لينت_لينت_نتيجة": "valohai_yaml.lint.LintResult",
    "فالوهي_يامل_لينت_لينت_نتيجة_أضف_خطأ": "valohai_yaml.lint.LintResult.add_error",
    "فالوهي_يامل_لينت_لينت_نتيجة_أضف_هينت": "valohai_yaml.lint.LintResult.add_hint",
    "فالوهي_يامل_لينت_لينت_نتيجة_أضف_وارنينج": "valohai_yaml.lint.LintResult.add_warning",
    "فالوهي_يامل_لينت_لينت_نتيجة_هل_فاليد": "valohai_yaml.lint.LintResult.is_valid",
    "فالوهي_يامل_وبجس_أساس_عنصر": "valohai_yaml.objs.base.Item",
    "فالوهي_يامل_وبجس_أساس_عنصر_افتراضي_ميرج": "valohai_yaml.objs.base.Item.default_merge",
    "فالوهي_يامل_وبجس_أساس_عنصر_بارس": "valohai_yaml.objs.base.Item.parse",
    "فالوهي_يامل_وبجس_أساس_عنصر_جلب_بيانات": "valohai_yaml.objs.base.Item.get_data",
    "فالوهي_يامل_وبجس_أساس_عنصر_سيرياليز": "valohai_yaml.objs.base.Item.serialize",
    "فالوهي_يامل_وبجس_أساس_عنصر_لينت": "valohai_yaml.objs.base.Item.lint",
    "فالوهي_يامل_وبجس_أساس_عنصر_ميرج_ويث": "valohai_yaml.objs.base.Item.merge_with",
    "فالوهي_يامل_وبجس_إعداد_إعداد": "valohai_yaml.objs.config.Config",
    "فالوهي_يامل_وبجس_إعداد_إعداد_افتراضي_ميرج": "valohai_yaml.objs.config.Config.default_merge",
    "فالوهي_يامل_وبجس_إعداد_إعداد_بارس": "valohai_yaml.objs.config.Config.parse",
    "فالوهي_يامل_وبجس_إعداد_إعداد_جلب_توب_ليفيل_بارسيرس": "valohai_yaml.objs.config.Config.get_top_level_parsers",
    "فالوهي_يامل_وبجس_إعداد_إعداد_جلب_ستيب_حسب": "valohai_yaml.objs.config.Config.get_step_by",
    "فالوهي_يامل_وبجس_إعداد_إعداد_سيرياليز": "valohai_yaml.objs.config.Config.serialize",
    "فالوهي_يامل_وبجس_إعداد_إعداد_لينت": "valohai_yaml.objs.config.Config.lint",
    "فالوهي_يامل_وبجس_باراميتير_باراميتير": "valohai_yaml.objs.parameter.Parameter",
    "فالوهي_يامل_وبجس_باراميتير_باراميتير_بارس": "valohai_yaml.objs.parameter.Parameter.parse",
    "فالوهي_يامل_وبجس_باراميتير_باراميتير_جلب_بيانات": "valohai_yaml.objs.parameter.Parameter.get_data",
    "فالوهي_يامل_وبجس_باراميتير_باراميتير_فاليدات": "valohai_yaml.objs.parameter.Parameter.validate",
    "فالوهي_يامل_وبجس_باراميتير_باراميتير_فورمات_كلي": "valohai_yaml.objs.parameter.Parameter.format_cli",
    "فالوهي_يامل_وبجس_باراميتير_باراميتير_لينت": "valohai_yaml.objs.parameter.Parameter.lint",
    "فالوهي_يامل_وبجس_باراميتير_طبّق_باراميتير_طبّق": "valohai_yaml.objs.parameter_map.ParameterMap",
    "فالوهي_يامل_وبجس_باراميتير_طبّق_باراميتير_طبّق_بويلد_باراميتير_حسب_اسم": "valohai_yaml.objs.parameter_map.ParameterMap.build_parameter_by_name",
    "فالوهي_يامل_وبجس_باراميتير_طبّق_باراميتير_طبّق_بويلد_باراميتيرس": "valohai_yaml.objs.parameter_map.ParameterMap.build_parameters",
    "فالوهي_يامل_وبجس_باراميتير_مولتيبل_نمط": "valohai_yaml.objs.parameter.MultipleMode",
    "فالوهي_يامل_وبجس_باراميتير_مولتيبل_نمط_كاست": "valohai_yaml.objs.parameter.MultipleMode.cast",
    "فالوهي_يامل_وبجس_باراميتير_ويدجيت_باراميتير_ويدجيت": "valohai_yaml.objs.parameter_widget.ParameterWidget",
    "فالوهي_يامل_وبجس_باراميتير_ويدجيت_باراميتير_ويدجيت_بارس": "valohai_yaml.objs.parameter_widget.ParameterWidget.parse",
    "فالوهي_يامل_وبجس_باراميتير_ويدجيت_باراميتير_ويدجيت_سيرياليز": "valohai_yaml.objs.parameter_widget.ParameterWidget.serialize",
    "فالوهي_يامل_وبجس_بيبيلينيس_بيبيلين_باراميتير_بيبيلين_باراميتير": "valohai_yaml.objs.pipelines.pipeline_parameter.PipelineParameter",
    "فالوهي_يامل_وبجس_بيبيلينيس_بيبيلين_باراميتير_بيبيلين_باراميتير_بارس": "valohai_yaml.objs.pipelines.pipeline_parameter.PipelineParameter.parse",
    "فالوهي_يامل_وبجس_بيبيلينيس_بيبيلين_باراميتير_بيبيلين_باراميتير_لينت": "valohai_yaml.objs.pipelines.pipeline_parameter.PipelineParameter.lint",
    "فالوهي_يامل_وبجس_بيبيلينيس_بيبيلين_بيبيلين": "valohai_yaml.objs.pipelines.pipeline.Pipeline",
    "فالوهي_يامل_وبجس_بيبيلينيس_بيبيلين_بيبيلين_افتراضي_ميرج": "valohai_yaml.objs.pipelines.pipeline.Pipeline.default_merge",
    "فالوهي_يامل_وبجس_بيبيلينيس_بيبيلين_بيبيلين_بارس": "valohai_yaml.objs.pipelines.pipeline.Pipeline.parse",
    "فالوهي_يامل_وبجس_بيبيلينيس_بيبيلين_بيبيلين_جلب_بيانات": "valohai_yaml.objs.pipelines.pipeline.Pipeline.get_data",
    "فالوهي_يامل_وبجس_بيبيلينيس_بيبيلين_بيبيلين_جلب_نود_حسب": "valohai_yaml.objs.pipelines.pipeline.Pipeline.get_node_by",
    "فالوهي_يامل_وبجس_بيبيلينيس_بيبيلين_بيبيلين_لينت": "valohai_yaml.objs.pipelines.pipeline.Pipeline.lint",
    "فالوهي_يامل_وبجس_بيبيلينيس_تاسك_نود_تاسك_نود": "valohai_yaml.objs.pipelines.task_node.TaskNode",
    "فالوهي_يامل_وبجس_بيبيلينيس_تاسك_نود_تاسك_نود_جلب_باراميتير_ديفاولتس": "valohai_yaml.objs.pipelines.task_node.TaskNode.get_parameter_defaults",
    "فالوهي_يامل_وبجس_بيبيلينيس_تاسك_نود_تاسك_نود_سيرياليز": "valohai_yaml.objs.pipelines.task_node.TaskNode.serialize",
    "فالوهي_يامل_وبجس_بيبيلينيس_تاسك_نود_تاسك_نود_لينت": "valohai_yaml.objs.pipelines.task_node.TaskNode.lint",
    "فالوهي_يامل_وبجس_بيبيلينيس_ديبلويمينت_نود_ديبلويمينت_نود": "valohai_yaml.objs.pipelines.deployment_node.DeploymentNode",
    "فالوهي_يامل_وبجس_بيبيلينيس_ديبلويمينت_نود_ديبلويمينت_نود_لينت": "valohai_yaml.objs.pipelines.deployment_node.DeploymentNode.lint",
    "فالوهي_يامل_وبجس_بيبيلينيس_فاليداتيون_لينت_تاسك_ريفيرينك": "valohai_yaml.objs.pipelines.validation.lint_task_reference",
    "فالوهي_يامل_وبجس_بيبيلينيس_فاليداتيون_لينت_ستيب_ريفيرينك": "valohai_yaml.objs.pipelines.validation.lint_step_reference",
    "فالوهي_يامل_وبجس_بيبيلينيس_نود_اكتيون_نود_اكتيون": "valohai_yaml.objs.pipelines.node_action.NodeAction",
    "فالوهي_يامل_وبجس_بيبيلينيس_نود_اكتيون_نود_اكتيون_بارس": "valohai_yaml.objs.pipelines.node_action.NodeAction.parse",
    "فالوهي_يامل_وبجس_بيبيلينيس_نود_اكتيون_نود_اكتيون_جلب_بيانات": "valohai_yaml.objs.pipelines.node_action.NodeAction.get_data",
    "فالوهي_يامل_وبجس_بيبيلينيس_نود_اكتيون_نود_اكتيون_لينت": "valohai_yaml.objs.pipelines.node_action.NodeAction.lint",
    "فالوهي_يامل_وبجس_بيبيلينيس_نود_خطأ_اكتيون": "valohai_yaml.objs.pipelines.node.ErrorAction",
    "فالوهي_يامل_وبجس_بيبيلينيس_نود_خطأ_اكتيون_كاست": "valohai_yaml.objs.pipelines.node.ErrorAction.cast",
    "فالوهي_يامل_وبجس_بيبيلينيس_نود_نود": "valohai_yaml.objs.pipelines.node.Node",
    "فالوهي_يامل_وبجس_بيبيلينيس_نود_نود_بارس_كواليفينج": "valohai_yaml.objs.pipelines.node.Node.parse_qualifying",
    "فالوهي_يامل_وبجس_بيبيلينيس_نود_نود_جلب_بيانات": "valohai_yaml.objs.pipelines.node.Node.get_data",
    "فالوهي_يامل_وبجس_بيبيلينيس_نود_نود_سيرياليز": "valohai_yaml.objs.pipelines.node.Node.serialize",
    "فالوهي_يامل_وبجس_بيبيلينيس_نود_نود_لينت": "valohai_yaml.objs.pipelines.node.Node.lint",
    "فالوهي_يامل_وبجس_بيبيلينيس_وفيريد_وفيريد": "valohai_yaml.objs.pipelines.override.Override",
    "فالوهي_يامل_وبجس_بيبيلينيس_وفيريد_وفيريد_بارس": "valohai_yaml.objs.pipelines.override.Override.parse",
    "فالوهي_يامل_وبجس_بيبيلينيس_وفيريد_وفيريد_سيرياليز": "valohai_yaml.objs.pipelines.override.Override.serialize",
    "فالوهي_يامل_وبجس_بيبيلينيس_وفيريد_وفيريد_سيرياليز_إلى_تيمبلات": "valohai_yaml.objs.pipelines.override.Override.serialize_to_template",
    "فالوهي_يامل_وبجس_بيبيلينيس_وفيريد_وفيريد_لينت": "valohai_yaml.objs.pipelines.override.Override.lint",
    "فالوهي_يامل_وبجس_بيبيلينيس_وفيريد_وفيريد_ميرج_ويث_ستيب": "valohai_yaml.objs.pipelines.override.Override.merge_with_step",
    "فالوهي_يامل_وبجس_بيبيلينيس_يدج_ميرج_نمط_يدج_ميرج_نمط": "valohai_yaml.objs.pipelines.edge_merge_mode.EdgeMergeMode",
    "فالوهي_يامل_وبجس_بيبيلينيس_يدج_ميرج_نمط_يدج_ميرج_نمط_كاست": "valohai_yaml.objs.pipelines.edge_merge_mode.EdgeMergeMode.cast",
    "فالوهي_يامل_وبجس_بيبيلينيس_يدج_يدج": "valohai_yaml.objs.pipelines.edge.Edge",
    "فالوهي_يامل_وبجس_بيبيلينيس_يدج_يدج_بارس": "valohai_yaml.objs.pipelines.edge.Edge.parse",
    "فالوهي_يامل_وبجس_بيبيلينيس_يدج_يدج_جلب_بيانات": "valohai_yaml.objs.pipelines.edge.Edge.get_data",
    "فالوهي_يامل_وبجس_بيبيلينيس_يدج_يدج_جلب_يكسبانديد": "valohai_yaml.objs.pipelines.edge.Edge.get_expanded",
    "فالوهي_يامل_وبجس_بيبيلينيس_يدج_يدج_لينت": "valohai_yaml.objs.pipelines.edge.Edge.lint",
    "فالوهي_يامل_وبجس_بيبيلينيس_يكسيكوتيون_نود_يكسيكوتيون_نود": "valohai_yaml.objs.pipelines.execution_node.ExecutionNode",
    "فالوهي_يامل_وبجس_بيبيلينيس_يكسيكوتيون_نود_يكسيكوتيون_نود_جلب_باراميتير_ديفاولتس": "valohai_yaml.objs.pipelines.execution_node.ExecutionNode.get_parameter_defaults",
    "فالوهي_يامل_وبجس_بيبيلينيس_يكسيكوتيون_نود_يكسيكوتيون_نود_سيرياليز": "valohai_yaml.objs.pipelines.execution_node.ExecutionNode.serialize",
    "فالوهي_يامل_وبجس_بيبيلينيس_يكسيكوتيون_نود_يكسيكوتيون_نود_لينت": "valohai_yaml.objs.pipelines.execution_node.ExecutionNode.lint",
    "فالوهي_يامل_وبجس_تاسك_تاسك": "valohai_yaml.objs.task.Task",
    "فالوهي_يامل_وبجس_تاسك_تاسك_بارس": "valohai_yaml.objs.task.Task.parse",
    "فالوهي_يامل_وبجس_تاسك_تاسك_جلب_بيانات": "valohai_yaml.objs.task.Task.get_data",
    "فالوهي_يامل_وبجس_تاسك_تاسك_سيرياليز_إلى_تيمبلات": "valohai_yaml.objs.task.Task.serialize_to_template",
    "فالوهي_يامل_وبجس_تاسك_تاسك_عند_تشيلد_خطأ": "valohai_yaml.objs.task.TaskOnChildError",
    "فالوهي_يامل_وبجس_تاسك_تاسك_عند_تشيلد_خطأ_كاست": "valohai_yaml.objs.task.TaskOnChildError.cast",
    "فالوهي_يامل_وبجس_تاسك_تاسك_لينت": "valohai_yaml.objs.task.Task.lint",
    "فالوهي_يامل_وبجس_تاسك_تاسك_نوع": "valohai_yaml.objs.task.TaskType",
    "فالوهي_يامل_وبجس_تاسك_تاسك_نوع_كاست": "valohai_yaml.objs.task.TaskType.cast",
    "فالوهي_يامل_وبجس_ديبلويمينت_ديبلويمينت": "valohai_yaml.objs.deployment.Deployment",
    "فالوهي_يامل_وبجس_ديبلويمينت_ديبلويمينت_لينت": "valohai_yaml.objs.deployment.Deployment.lint",
    "فالوهي_يامل_وبجس_ستيب_بارس_كومون_ستيب_بروبيرتيس": "valohai_yaml.objs.step.parse_common_step_properties",
    "فالوهي_يامل_وبجس_ستيب_ستيب": "valohai_yaml.objs.step.Step",
    "فالوهي_يامل_وبجس_ستيب_ستيب_افتراضي_ميرج": "valohai_yaml.objs.step.Step.default_merge",
    "فالوهي_يامل_وبجس_ستيب_ستيب_بارس": "valohai_yaml.objs.step.Step.parse",
    "فالوهي_يامل_وبجس_ستيب_ستيب_بويلد_كوماند": "valohai_yaml.objs.step.Step.build_command",
    "فالوهي_يامل_وبجس_ستيب_ستيب_جلب_باراميتير_ديفاولتس": "valohai_yaml.objs.step.Step.get_parameter_defaults",
    "فالوهي_يامل_وبجس_ستيب_ستيب_سيرياليز": "valohai_yaml.objs.step.Step.serialize",
    "فالوهي_يامل_وبجس_ستيب_ستيب_لينت": "valohai_yaml.objs.step.Step.lint",
    "فالوهي_يامل_وبجس_فاريانت_باراميتير_فاريانت_باراميتير": "valohai_yaml.objs.variant_parameter.VariantParameter",
    "فالوهي_يامل_وبجس_فاريانت_باراميتير_فاريانت_باراميتير_ستيل": "valohai_yaml.objs.variant_parameter.VariantParameterStyle",
    "فالوهي_يامل_وبجس_فاريانت_باراميتير_فاريانت_باراميتير_ستيل_كاست": "valohai_yaml.objs.variant_parameter.VariantParameterStyle.cast",
    "فالوهي_يامل_وبجس_ماونت_ماونت": "valohai_yaml.objs.mount.Mount",
    "فالوهي_يامل_وبجس_ماونت_ماونت_بارس": "valohai_yaml.objs.mount.Mount.parse",
    "فالوهي_يامل_وبجس_ماونت_ماونت_جلب_بيانات": "valohai_yaml.objs.mount.Mount.get_data",
    "فالوهي_يامل_وبجس_ملف_ملف": "valohai_yaml.objs.file.File",
    "فالوهي_يامل_وبجس_ملف_ملف_جلب_بيانات": "valohai_yaml.objs.file.File.get_data",
    "فالوهي_يامل_وبجس_وتيلس_استهلك_اري_من": "valohai_yaml.objs.utils.consume_array_of",
    "فالوهي_يامل_وبجس_وتيلس_تشيك_نوع_اند_ديكتيفي": "valohai_yaml.objs.utils.check_type_and_dictify",
    "فالوهي_يامل_وبجس_وتيلس_تشيك_نوع_اند_ليستيفي": "valohai_yaml.objs.utils.check_type_and_listify",
    "فالوهي_يامل_وبجس_وتيلس_سيرياليز_ينتو": "valohai_yaml.objs.utils.serialize_into",
    "فالوهي_يامل_وبجس_وركلود_ريساورسيس_ريساورك_CPU": "valohai_yaml.objs.workload_resources.ResourceCPU",
    "فالوهي_يامل_وبجس_وركلود_ريساورسيس_ريساورك_CPU_جلب_بيانات": "valohai_yaml.objs.workload_resources.ResourceCPU.get_data",
    "فالوهي_يامل_وبجس_وركلود_ريساورسيس_ريساورك_ديفيسيس": "valohai_yaml.objs.workload_resources.ResourceDevices",
    "فالوهي_يامل_وبجس_وركلود_ريساورسيس_ريساورك_ديفيسيس_بارس": "valohai_yaml.objs.workload_resources.ResourceDevices.parse",
    "فالوهي_يامل_وبجس_وركلود_ريساورسيس_ريساورك_ديفيسيس_جلب_بيانات_ور_لاشيء": "valohai_yaml.objs.workload_resources.ResourceDevices.get_data_or_none",
    "فالوهي_يامل_وبجس_وركلود_ريساورسيس_ريساورك_ميموري": "valohai_yaml.objs.workload_resources.ResourceMemory",
    "فالوهي_يامل_وبجس_وركلود_ريساورسيس_ريساورك_ميموري_جلب_بيانات": "valohai_yaml.objs.workload_resources.ResourceMemory.get_data",
    "فالوهي_يامل_وبجس_وركلود_ريساورسيس_وركلود_ريساورسيس": "valohai_yaml.objs.workload_resources.WorkloadResources",
    "فالوهي_يامل_وبجس_وركلود_ريساورسيس_وركلود_ريساورسيس_بارس": "valohai_yaml.objs.workload_resources.WorkloadResources.parse",
    "فالوهي_يامل_وبجس_وركلود_ريساورسيس_وركلود_ريساورسيس_جلب_بيانات": "valohai_yaml.objs.workload_resources.WorkloadResources.get_data",
    "فالوهي_يامل_وبجس_وركلود_ريساورسيس_وركلود_ريساورك_عنصر": "valohai_yaml.objs.workload_resources.WorkloadResourceItem",
    "فالوهي_يامل_وبجس_وركلود_ريساورسيس_وركلود_ريساورك_عنصر_جلب_بيانات_ور_لاشيء": "valohai_yaml.objs.workload_resources.WorkloadResourceItem.get_data_or_none",
    "فالوهي_يامل_وبجس_ينبوت_دونلود_ينتينت": "valohai_yaml.objs.input.DownloadIntent",
    "فالوهي_يامل_وبجس_ينبوت_دونلود_ينتينت_كاست": "valohai_yaml.objs.input.DownloadIntent.cast",
    "فالوهي_يامل_وبجس_ينبوت_كيب_ديريكتوريس": "valohai_yaml.objs.input.KeepDirectories",
    "فالوهي_يامل_وبجس_ينبوت_كيب_ديريكتوريس_كاست": "valohai_yaml.objs.input.KeepDirectories.cast",
    "فالوهي_يامل_وبجس_ينبوت_ينبوت": "valohai_yaml.objs.input.Input",
    "فالوهي_يامل_وبجس_ينبوت_ينبوت_جلب_بيانات": "valohai_yaml.objs.input.Input.get_data",
    "فالوهي_يامل_وبجس_يندبوينت_يندبوينت": "valohai_yaml.objs.endpoint.Endpoint",
    "فالوهي_يامل_وبجس_يندبوينت_يندبوينت_بارس": "valohai_yaml.objs.endpoint.Endpoint.parse",
    "فالوهي_يامل_وبجس_يندبوينت_يندبوينت_لينت": "valohai_yaml.objs.endpoint.Endpoint.lint",
    "فالوهي_يامل_وبجس_ينفيرونمينت_فاريابل_ينفيرونمينت_فاريابل": "valohai_yaml.objs.environment_variable.EnvironmentVariable",
    "فالوهي_يامل_وتيلس_اقرأ_يامل": "valohai_yaml.utils.read_yaml",
    "فالوهي_يامل_وتيلس_تيرمينال_ستيل": "valohai_yaml.utils.terminal.style",
    "فالوهي_يامل_وتيلس_تيرمينال_نوب_ستيل": "valohai_yaml.utils.terminal.noop_style",
    "فالوهي_يامل_وتيلس_دوراتيون_بارس_دوراتيون": "valohai_yaml.utils.duration.parse_duration",
    "فالوهي_يامل_وتيلس_دوراتيون_بارس_دوراتيون_نص": "valohai_yaml.utils.duration.parse_duration_string",
    "فالوهي_يامل_وتيلس_سناك_كاس_مفاتيح": "valohai_yaml.utils.snake_case_keys",
    "فالوهي_يامل_وتيلس_فيرسيون_جلب_كورينت_فيرسيون": "valohai_yaml.utils.version.get_current_version",
    "فالوهي_يامل_وتيلس_ليستيفي": "valohai_yaml.utils.listify",
    "فالوهي_يامل_وتيلس_لينت_لينت_يتيرابليس": "valohai_yaml.utils.lint.lint_iterables",
    "فالوهي_يامل_وتيلس_لينت_لينت_يكسبريسيون": "valohai_yaml.utils.lint.lint_expression",
    "فالوهي_يامل_وتيلس_ماركدون_دوك_أنواع_ديفينيتيون": "valohai_yaml.utils.markdown_doc.types.Definition",
    "فالوهي_يامل_وتيلس_ماركدون_دوك_بارسيرس_بارس_توب_ليفيل_عنصر_ريفس": "valohai_yaml.utils.markdown_doc.parsers.parse_top_level_item_refs",
    "فالوهي_يامل_وتيلس_ماركدون_دوك_بارسيرس_بارس_ديفينيتيون": "valohai_yaml.utils.markdown_doc.parsers.parse_definition",
    "فالوهي_يامل_وتيلس_ماركدون_دوك_بارسيرس_بارس_ديفينيتيونس": "valohai_yaml.utils.markdown_doc.parsers.parse_definitions",
    "فالوهي_يامل_وتيلس_ماركدون_دوك_دوك_جينيراتور_جينيرات_ستشيما_دوك": "valohai_yaml.utils.markdown_doc.doc_generator.generate_schema_doc",
    "فالوهي_يامل_وتيلس_ماركدون_دوك_فورماتيرس_فورمات_بروبيرتي": "valohai_yaml.utils.markdown_doc.formatters.format_property",
    "فالوهي_يامل_وتيلس_ماركدون_دوك_فورماتيرس_فورمات_دوك_كونتينت": "valohai_yaml.utils.markdown_doc.formatters.format_doc_content",
    "فالوهي_يامل_وتيلس_ميرج_ميرج_ديكتس": "valohai_yaml.utils.merge.merge_dicts",
    "فالوهي_يامل_وتيلس_ميرج_ميرج_سيمبل": "valohai_yaml.utils.merge.merge_simple",
    "فالوهي_يامل_وتيلس_نود_سوكيت_وتيلس_جلب_سوكيت_نص": "valohai_yaml.utils.node_socket_utils.get_socket_str",
    "فالوهي_يامل_وتيلس_نود_سوكيت_وتيلس_قسّم_سوكيت_نص": "valohai_yaml.utils.node_socket_utils.split_socket_str",
    "فالوهي_يامل_يكسكس_فاليداتيون_خطأ": "valohai_yaml.excs.ValidationError",
    "فالوهي_يامل_يكسكس_فاليداتيون_يرورس": "valohai_yaml.excs.ValidationErrors",
    "فالوهي_يامل_يكسكس_ينفاليد_نوع": "valohai_yaml.excs.InvalidType",
}

VALOHAI_YAML_CONSTS = {
    "فالوهي_يامل_كوماندس_TYPE_تشيكينج": "valohai_yaml.commands.TYPE_CHECKING",
    "فالوهي_يامل_لينت_TYPE_تشيكينج": "valohai_yaml.lint.TYPE_CHECKING",
    "فالوهي_يامل_وبجس_أساس_TYPE_تشيكينج": "valohai_yaml.objs.base.TYPE_CHECKING",
    "فالوهي_يامل_وبجس_إعداد_TYPE_تشيكينج": "valohai_yaml.objs.config.TYPE_CHECKING",
    "فالوهي_يامل_وبجس_باراميتير_TYPE_تشيكينج": "valohai_yaml.objs.parameter.TYPE_CHECKING",
    "فالوهي_يامل_وبجس_باراميتير_طبّق_TYPE_تشيكينج": "valohai_yaml.objs.parameter_map.TYPE_CHECKING",
    "فالوهي_يامل_وبجس_باراميتير_ويدجيت_TYPE_تشيكينج": "valohai_yaml.objs.parameter_widget.TYPE_CHECKING",
    "فالوهي_يامل_وبجس_بيبيلينيس_بيبيلين_TYPE_تشيكينج": "valohai_yaml.objs.pipelines.pipeline.TYPE_CHECKING",
    "فالوهي_يامل_وبجس_بيبيلينيس_بيبيلين_باراميتير_TYPE_تشيكينج": "valohai_yaml.objs.pipelines.pipeline_parameter.TYPE_CHECKING",
    "فالوهي_يامل_وبجس_بيبيلينيس_تاسك_نود_TYPE_تشيكينج": "valohai_yaml.objs.pipelines.task_node.TYPE_CHECKING",
    "فالوهي_يامل_وبجس_بيبيلينيس_ديبلويمينت_نود_TYPE_تشيكينج": "valohai_yaml.objs.pipelines.deployment_node.TYPE_CHECKING",
    "فالوهي_يامل_وبجس_بيبيلينيس_فاليداتيون_TYPE_تشيكينج": "valohai_yaml.objs.pipelines.validation.TYPE_CHECKING",
    "فالوهي_يامل_وبجس_بيبيلينيس_نود_TYPE_تشيكينج": "valohai_yaml.objs.pipelines.node.TYPE_CHECKING",
    "فالوهي_يامل_وبجس_بيبيلينيس_نود_اكتيون_TYPE_تشيكينج": "valohai_yaml.objs.pipelines.node_action.TYPE_CHECKING",
    "فالوهي_يامل_وبجس_بيبيلينيس_وفيريد_TYPE_تشيكينج": "valohai_yaml.objs.pipelines.override.TYPE_CHECKING",
    "فالوهي_يامل_وبجس_بيبيلينيس_يدج_TYPE_تشيكينج": "valohai_yaml.objs.pipelines.edge.TYPE_CHECKING",
    "فالوهي_يامل_وبجس_بيبيلينيس_يكسيكوتيون_نود_TYPE_تشيكينج": "valohai_yaml.objs.pipelines.execution_node.TYPE_CHECKING",
    "فالوهي_يامل_وبجس_تاسك_TYPE_تشيكينج": "valohai_yaml.objs.task.TYPE_CHECKING",
    "فالوهي_يامل_وبجس_ديبلويمينت_TYPE_تشيكينج": "valohai_yaml.objs.deployment.TYPE_CHECKING",
    "فالوهي_يامل_وبجس_ستيب_TYPE_تشيكينج": "valohai_yaml.objs.step.TYPE_CHECKING",
    "فالوهي_يامل_وبجس_ماونت_TYPE_تشيكينج": "valohai_yaml.objs.mount.TYPE_CHECKING",
    "فالوهي_يامل_وبجس_ملف_TYPE_تشيكينج": "valohai_yaml.objs.file.TYPE_CHECKING",
    "فالوهي_يامل_وبجس_وتيلس_TYPE_تشيكينج": "valohai_yaml.objs.utils.TYPE_CHECKING",
    "فالوهي_يامل_وبجس_وركلود_ريساورسيس_TYPE_تشيكينج": "valohai_yaml.objs.workload_resources.TYPE_CHECKING",
    "فالوهي_يامل_وبجس_ينبوت_TYPE_تشيكينج": "valohai_yaml.objs.input.TYPE_CHECKING",
    "فالوهي_يامل_وبجس_يندبوينت_TYPE_تشيكينج": "valohai_yaml.objs.endpoint.TYPE_CHECKING",
    "فالوهي_يامل_وتيلس_TYPE_تشيكينج": "valohai_yaml.utils.TYPE_CHECKING",
    "فالوهي_يامل_وتيلس_لينت_TYPE_تشيكينج": "valohai_yaml.utils.lint.TYPE_CHECKING",
    "فالوهي_يامل_وتيلس_ماركدون_دوك_فورماتيرس_TYPE_تشيكينج": "valohai_yaml.utils.markdown_doc.formatters.TYPE_CHECKING",
}

IMPORT_MODULES = ['valohai_yaml', 'valohai_yaml.commands', 'valohai_yaml.excs', 'valohai_yaml.lint', 'valohai_yaml.objs.base', 'valohai_yaml.objs.config', 'valohai_yaml.objs.deployment', 'valohai_yaml.objs.endpoint', 'valohai_yaml.objs.environment_variable', 'valohai_yaml.objs.file', 'valohai_yaml.objs.input', 'valohai_yaml.objs.mount', 'valohai_yaml.objs.parameter', 'valohai_yaml.objs.parameter_map', 'valohai_yaml.objs.parameter_widget', 'valohai_yaml.objs.pipelines.deployment_node', 'valohai_yaml.objs.pipelines.edge', 'valohai_yaml.objs.pipelines.edge_merge_mode', 'valohai_yaml.objs.pipelines.execution_node', 'valohai_yaml.objs.pipelines.node', 'valohai_yaml.objs.pipelines.node_action', 'valohai_yaml.objs.pipelines.override', 'valohai_yaml.objs.pipelines.pipeline', 'valohai_yaml.objs.pipelines.pipeline_parameter', 'valohai_yaml.objs.pipelines.task_node', 'valohai_yaml.objs.pipelines.validation', 'valohai_yaml.objs.step', 'valohai_yaml.objs.task', 'valohai_yaml.objs.utils', 'valohai_yaml.objs.variant_parameter', 'valohai_yaml.objs.workload_resources', 'valohai_yaml.parsing', 'valohai_yaml.pipelines.conversion', 'valohai_yaml.utils', 'valohai_yaml.utils.duration', 'valohai_yaml.utils.lint', 'valohai_yaml.utils.markdown_doc.doc_generator', 'valohai_yaml.utils.markdown_doc.formatters', 'valohai_yaml.utils.markdown_doc.parsers', 'valohai_yaml.utils.markdown_doc.types', 'valohai_yaml.utils.merge', 'valohai_yaml.utils.node_socket_utils', 'valohai_yaml.utils.terminal', 'valohai_yaml.utils.version', 'valohai_yaml.validation']
IMPORT_CHECK = r"(?<![\w.])(?:valohai_yaml)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

VALOHAI_YAML_HELP = [
    "# valohai_yaml - مكتبة valohai_yaml للغة APL",
]

_VALOHAI_YAML_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _valohai_yaml_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in VALOHAI_YAML_CONSTS:
        return VALOHAI_YAML_CONSTS[word]
    if word in VALOHAI_YAML_FUNCS:
        return VALOHAI_YAML_FUNCS[word] + (open_paren or "")
    return match.group(0)


def VALOHAI_YAML_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _VALOHAI_YAML_TOKEN.sub(_valohai_yaml_replace, text)
