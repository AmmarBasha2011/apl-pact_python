"""مولّد تلقائياً — مكتبة pact_python لـ APL.

مكتبة pact للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pact، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PACT_PYTHON_FUNCS = {
    "باكت_أنواع_حالة_هاندلير_ارجس": "pact.types.StateHandlerArgs",
    "باكت_أنواع_ميساج": "pact.types.Message",
    "باكت_أنواع_ميساج_برودوسير_ارجس": "pact.types.MessageProducerArgs",
    "باكت_أنواع_ونسيت": "pact.types.Unset",
    "باكت_باكت_باكت": "pact.pact.Pact",
    "باكت_باكت_باكت_اكتب_ملف": "pact.pact.Pact.write_file",
    "باكت_باكت_باكت_سيرف": "pact.pact.Pact.serve",
    "باكت_باكت_باكت_سيرفير": "pact.pact.PactServer",
    "باكت_باكت_باكت_سيرفير_اكتب_ملف": "pact.pact.PactServer.write_file",
    "باكت_باكت_باكت_فيريفي": "pact.pact.Pact.verify",
    "باكت_باكت_باكت_وبون_ريسيفينج": "pact.pact.Pact.upon_receiving",
    "باكت_باكت_باكت_وسينج_بلوجين": "pact.pact.Pact.using_plugin",
    "باكت_باكت_باكت_ويث_سبيسيفيكاتيون": "pact.pact.Pact.with_specification",
    "باكت_باكت_باكت_ويث_ميتاداتا": "pact.pact.Pact.with_metadata",
    "باكت_باكت_باكت_ينتيراكتيونس": "pact.pact.Pact.interactions",
    "باكت_بلوجينس_بلوجين_سجل_ينتري": "pact.plugins.PluginLogEntry",
    "باكت_بلوجينس_بلوجين_سجل_ينتري_فروم_قاموس": "pact.plugins.PluginLogEntry.from_dict",
    "باكت_بلوجينس_جلب_لوجس": "pact.plugins.get_logs",
    "باكت_تسجيل_إلى_في_ليفيل": "pact.logging.to_ffi_level",
    "باكت_تسجيل_ضبط_تيست_شغّل_يد": "pact.logging.set_test_run_id",
    "باكت_تسجيل_فروم_في_ليفيل": "pact.logging.from_ffi_level",
    "باكت_تسجيل_فورواردينج_ليفيل": "pact.logging.forwarding_level",
    "باكت_تسجيل_ينسور_ينيتياليسيد": "pact.logging.ensure_initialised",
    "باكت_جينيرات_بروفيدير_حالة": "pact.generate.provider_state",
    "باكت_جينيرات_بولين": "pact.generate.boolean",
    "باكت_جينيرات_تاريخ": "pact.generate.date",
    "باكت_جينيرات_تاريخ_ووقت": "pact.generate.datetime",
    "باكت_جينيرات_تيميستامب": "pact.generate.timestamp",
    "باكت_جينيرات_جينيراتور_جينيريك_جينيراتور": "pact.generate.generator.GenericGenerator",
    "باكت_جينيرات_جينيراتور_جينيريك_جينيراتور_إلى_جينيراتور_جسون": "pact.generate.generator.GenericGenerator.to_generator_json",
    "باكت_جينيرات_جينيراتور_جينيريك_جينيراتور_إلى_ينتيجراتيون_جسون": "pact.generate.generator.GenericGenerator.to_integration_json",
    "باكت_جينيرات_جينيراتور_مجرد_جينيراتور": "pact.generate.generator.AbstractGenerator",
    "باكت_جينيرات_جينيراتور_مجرد_جينيراتور_إلى_جينيراتور_جسون": "pact.generate.generator.AbstractGenerator.to_generator_json",
    "باكت_جينيرات_جينيراتور_مجرد_جينيراتور_إلى_ينتيجراتيون_جسون": "pact.generate.generator.AbstractGenerator.to_integration_json",
    "باكت_جينيرات_ديسيمال": "pact.generate.decimal",
    "باكت_جينيرات_ريجيكس": "pact.generate.regex",
    "باكت_جينيرات_صحيح": "pact.generate.int",
    "باكت_جينيرات_عشري": "pact.generate.float",
    "باكت_جينيرات_منطقي": "pact.generate.bool",
    "باكت_جينيرات_موك_سيرفير_ورل": "pact.generate.mock_server_url",
    "باكت_جينيرات_نص": "pact.generate.str",
    "باكت_جينيرات_نص_2": "pact.generate.string",
    "باكت_جينيرات_هيكس": "pact.generate.hex",
    "باكت_جينيرات_هيكساديسيمال": "pact.generate.hexadecimal",
    "باكت_جينيرات_وقت": "pact.generate.time",
    "باكت_جينيرات_ويد": "pact.generate.uuid",
    "باكت_جينيرات_ينتيجير": "pact.generate.integer",
    "باكت_خطأ_باكت_خطأ": "pact.error.PactError",
    "باكت_خطأ_باكت_فيريفيكاتيون_خطأ": "pact.error.PactVerificationError",
    "باكت_خطأ_بودي_ميسماتش": "pact.error.BodyMismatch",
    "باكت_خطأ_بودي_نوع_ميسماتش": "pact.error.BodyTypeMismatch",
    "باكت_خطأ_جينيريك_ميسماتش": "pact.error.GenericMismatch",
    "باكت_خطأ_ريكويست_ميسماتش": "pact.error.RequestMismatch",
    "باكت_خطأ_ريكويست_نوت_فاوند": "pact.error.RequestNotFound",
    "باكت_خطأ_ستاتوس_ميسماتش": "pact.error.StatusMismatch",
    "باكت_خطأ_كويري_ميسماتش": "pact.error.QueryMismatch",
    "باكت_خطأ_مسار_ميسماتش": "pact.error.PathMismatch",
    "باكت_خطأ_ميتاداتا_ميسماتش": "pact.error.MetadataMismatch",
    "باكت_خطأ_ميثود_ميسماتش": "pact.error.MethodMismatch",
    "باكت_خطأ_ميسماتش": "pact.error.Mismatch",
    "باكت_خطأ_ميسماتش_فروم_قاموس": "pact.error.Mismatch.from_dict",
    "باكت_خطأ_ميسماتشيس_خطأ": "pact.error.MismatchesError",
    "باكت_خطأ_ميسينج_ريكويست": "pact.error.MissingRequest",
    "باكت_خطأ_هيدير_ميسماتش": "pact.error.HeaderMismatch",
    "باكت_خطأ_ينتيراكتيون_فيريفيكاتيون_خطأ": "pact.error.InteractionVerificationError",
    "باكت_طابق_اري_كونتينينج": "pact.match.array_containing",
    "باكت_طابق_بولين": "pact.match.boolean",
    "باكت_طابق_تاريخ": "pact.match.date",
    "باكت_طابق_تاريخ_ووقت": "pact.match.datetime",
    "باكت_طابق_تيميستامب": "pact.match.timestamp",
    "باكت_طابق_ديسيمال": "pact.match.decimal",
    "باكت_طابق_رقم": "pact.match.number",
    "باكت_طابق_ريجيكس": "pact.match.regex",
    "باكت_طابق_صحيح": "pact.match.int",
    "باكت_طابق_عشري": "pact.match.float",
    "باكت_طابق_كونتينت_نوع": "pact.match.content_type",
    "باكت_طابق_لاشيء": "pact.match.none",
    "باكت_طابق_ليك": "pact.match.like",
    "باكت_طابق_ماتشير_اري_يحتوي_ماتشير": "pact.match.matcher.ArrayContainsMatcher",
    "باكت_طابق_ماتشير_اري_يحتوي_ماتشير_إلى_ماتشينج_رول": "pact.match.matcher.ArrayContainsMatcher.to_matching_rule",
    "باكت_طابق_ماتشير_اري_يحتوي_ماتشير_إلى_ينتيجراتيون_جسون": "pact.match.matcher.ArrayContainsMatcher.to_integration_json",
    "باكت_طابق_ماتشير_اند_ماتشير": "pact.match.matcher.AndMatcher",
    "باكت_طابق_ماتشير_اند_ماتشير_إلى_ماتشينج_رول": "pact.match.matcher.AndMatcher.to_matching_rule",
    "باكت_طابق_ماتشير_اند_ماتشير_إلى_ينتيجراتيون_جسون": "pact.match.matcher.AndMatcher.to_integration_json",
    "باكت_طابق_ماتشير_جينيريك_ماتشير": "pact.match.matcher.GenericMatcher",
    "باكت_طابق_ماتشير_جينيريك_ماتشير_إلى_ماتشينج_رول": "pact.match.matcher.GenericMatcher.to_matching_rule",
    "باكت_طابق_ماتشير_جينيريك_ماتشير_إلى_ينتيجراتيون_جسون": "pact.match.matcher.GenericMatcher.to_integration_json",
    "باكت_طابق_ماتشير_ماتشينج_رول_JSON_ينكودير": "pact.match.matcher.MatchingRuleJSONEncoder",
    "باكت_طابق_ماتشير_ماتشينج_رول_JSON_ينكودير_افتراضي": "pact.match.matcher.MatchingRuleJSONEncoder.default",
    "باكت_طابق_ماتشير_مجرد_ماتشير": "pact.match.matcher.AbstractMatcher",
    "باكت_طابق_ماتشير_مجرد_ماتشير_إلى_ماتشينج_رول": "pact.match.matcher.AbstractMatcher.to_matching_rule",
    "باكت_طابق_ماتشير_مجرد_ماتشير_إلى_ينتيجراتيون_جسون": "pact.match.matcher.AbstractMatcher.to_integration_json",
    "باكت_طابق_ماتشير_مجرد_ماتشير_يملك_قيمة": "pact.match.matcher.AbstractMatcher.has_value",
    "باكت_طابق_ماتشير_يتش_قيمة_ماتشير": "pact.match.matcher.EachValueMatcher",
    "باكت_طابق_ماتشير_يتش_قيمة_ماتشير_إلى_ماتشينج_رول": "pact.match.matcher.EachValueMatcher.to_matching_rule",
    "باكت_طابق_ماتشير_يتش_قيمة_ماتشير_إلى_ينتيجراتيون_جسون": "pact.match.matcher.EachValueMatcher.to_integration_json",
    "باكت_طابق_ماتشير_يتش_مفتاح_ماتشير": "pact.match.matcher.EachKeyMatcher",
    "باكت_طابق_ماتشير_يتش_مفتاح_ماتشير_إلى_ماتشينج_رول": "pact.match.matcher.EachKeyMatcher.to_matching_rule",
    "باكت_طابق_ماتشير_يتش_مفتاح_ماتشير_إلى_ينتيجراتيون_جسون": "pact.match.matcher.EachKeyMatcher.to_integration_json",
    "باكت_طابق_ماتشير_ينتيجراتيون_JSON_ينكودير": "pact.match.matcher.IntegrationJSONEncoder",
    "باكت_طابق_ماتشير_ينتيجراتيون_JSON_ينكودير_افتراضي": "pact.match.matcher.IntegrationJSONEncoder.default",
    "باكت_طابق_منطقي": "pact.match.bool",
    "باكت_طابق_نص": "pact.match.str",
    "باكت_طابق_نص_2": "pact.match.string",
    "باكت_طابق_نوع": "pact.match.type",
    "باكت_طابق_نول": "pact.match.null",
    "باكت_طابق_وقت": "pact.match.time",
    "باكت_طابق_ويد": "pact.match.uuid",
    "باكت_طابق_يتش_قيمة_مطابقات": "pact.match.each_value_matches",
    "باكت_طابق_يتش_ليك": "pact.match.each_like",
    "باكت_طابق_يتش_مفتاح_مطابقات": "pact.match.each_key_matches",
    "باكت_طابق_ينتيجير": "pact.match.integer",
    "باكت_طابق_ينكلوديس": "pact.match.includes",
    "باكت_فيريفير_بروكير_سيليكتور_بويلدير": "pact.verifier.BrokerSelectorBuilder",
    "باكت_فيريفير_بروكير_سيليكتور_بويلدير_استثناء_بيندينج": "pact.verifier.BrokerSelectorBuilder.exclude_pending",
    "باكت_فيريفير_بروكير_سيليكتور_بويلدير_استثناء_ويب": "pact.verifier.BrokerSelectorBuilder.exclude_wip",
    "باكت_فيريفير_بروكير_سيليكتور_بويلدير_بروفيدير_برانتش": "pact.verifier.BrokerSelectorBuilder.provider_branch",
    "باكت_فيريفير_بروكير_سيليكتور_بويلدير_بروفيدير_تاجس": "pact.verifier.BrokerSelectorBuilder.provider_tags",
    "باكت_فيريفير_بروكير_سيليكتور_بويلدير_بويلد": "pact.verifier.BrokerSelectorBuilder.build",
    "باكت_فيريفير_بروكير_سيليكتور_بويلدير_تضمين_بيندينج": "pact.verifier.BrokerSelectorBuilder.include_pending",
    "باكت_فيريفير_بروكير_سيليكتور_بويلدير_تضمين_ويب_سينك": "pact.verifier.BrokerSelectorBuilder.include_wip_since",
    "باكت_فيريفير_بروكير_سيليكتور_بويلدير_كونسومير_تاجس": "pact.verifier.BrokerSelectorBuilder.consumer_tags",
    "باكت_فيريفير_بروكير_سيليكتور_بويلدير_كونسومير_فيرسيون": "pact.verifier.BrokerSelectorBuilder.consumer_version",
    "باكت_فيريفير_بروكير_سيليكتور_بويلدير_كونسومير_فيرسيونس": "pact.verifier.BrokerSelectorBuilder.consumer_versions",
    "باكت_فيريفير_فيريفير": "pact.verifier.Verifier",
    "باكت_فيريفير_فيريفير_أضف_ترانسبورت": "pact.verifier.Verifier.add_transport",
    "باكت_فيريفير_فيريفير_أضف_ساورك": "pact.verifier.Verifier.add_source",
    "باكت_فيريفير_فيريفير_أضف_كوستوم_هيدير": "pact.verifier.Verifier.add_custom_header",
    "باكت_فيريفير_فيريفير_أضف_كوستوم_هيديرس": "pact.verifier.Verifier.add_custom_headers",
    "باكت_فيريفير_فيريفير_اوتبوت": "pact.verifier.Verifier.output",
    "باكت_فيريفير_فيريفير_بروكير_ساورك": "pact.verifier.Verifier.broker_source",
    "باكت_فيريفير_فيريفير_حالة_هاندلير": "pact.verifier.Verifier.state_handler",
    "باكت_فيريفير_فيريفير_ديسابل_سل_فيريفيكاتيون": "pact.verifier.Verifier.disable_ssl_verification",
    "باكت_فيريفير_فيريفير_صفّي": "pact.verifier.Verifier.filter",
    "باكت_فيريفير_فيريفير_صفّي_كونسوميرس": "pact.verifier.Verifier.filter_consumers",
    "باكت_فيريفير_فيريفير_ضبط_بوبليش_خيارات": "pact.verifier.Verifier.set_publish_options",
    "باكت_فيريفير_فيريفير_ضبط_خطأ_عند_يمبتي_باكت": "pact.verifier.Verifier.set_error_on_empty_pact",
    "باكت_فيريفير_فيريفير_ضبط_ريكويست_مهلة": "pact.verifier.Verifier.set_request_timeout",
    "باكت_فيريفير_فيريفير_ضبط_كولاوريد_اوتبوت": "pact.verifier.Verifier.set_coloured_output",
    "باكت_فيريفير_فيريفير_فولو_ريديريكتس": "pact.verifier.Verifier.follow_redirects",
    "باكت_فيريفير_فيريفير_فيريفي": "pact.verifier.Verifier.verify",
    "باكت_فيريفير_فيريفير_لوجس_فور_بروفيدير": "pact.verifier.Verifier.logs_for_provider",
    "باكت_فيريفير_فيريفير_ميساج_هاندلير": "pact.verifier.Verifier.message_handler",
    "باكت_كسمل_بودي": "pact.xml.body",
    "باكت_كسمل_كسمل_يليمينت": "pact.xml.XmlElement",
    "باكت_كسمل_كسمل_يليمينت_إلى_سيرياليزابل_قاموس": "pact.xml.XmlElement.to_serializable_dict",
    "باكت_كسمل_كسمل_يليمينت_يتش": "pact.xml.XmlElement.each",
    "باكت_كسمل_يليمينت": "pact.xml.element",
}

PACT_PYTHON_CONSTS = {
    "باكت_TYPE_تشيكينج": "pact.TYPE_CHECKING",
    "باكت_باكت_TYPE_تشيكينج": "pact.pact.TYPE_CHECKING",
    "باكت_بلوجينس_TYPE_تشيكينج": "pact.plugins.TYPE_CHECKING",
    "باكت_تسجيل_TRACE": "pact.logging.TRACE",
    "باكت_تسجيل_TYPE_تشيكينج": "pact.logging.TYPE_CHECKING",
    "باكت_تسجيل_افتراضي_LEVEL": "pact.logging.DEFAULT_LEVEL",
    "باكت_جينيرات_TYPE_تشيكينج": "pact.generate.TYPE_CHECKING",
    "باكت_جينيرات_جينيراتور_TYPE_تشيكينج": "pact.generate.generator.TYPE_CHECKING",
    "باكت_طابق_TYPE_تشيكينج": "pact.match.TYPE_CHECKING",
    "باكت_فيريفير_TYPE_تشيكينج": "pact.verifier.TYPE_CHECKING",
}

IMPORT_MODULES = ['pact', 'pact.error', 'pact.generate', 'pact.generate.generator', 'pact.logging', 'pact.match', 'pact.match.matcher', 'pact.pact', 'pact.plugins', 'pact.types', 'pact.verifier', 'pact.xml']
IMPORT_CHECK = r"(?<![\w.])(?:pact)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PACT_PYTHON_HELP = [
    "# pact_python - مكتبة pact للغة APL",
]

_PACT_PYTHON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pact_python_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PACT_PYTHON_CONSTS:
        return PACT_PYTHON_CONSTS[word]
    if word in PACT_PYTHON_FUNCS:
        return PACT_PYTHON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PACT_PYTHON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PACT_PYTHON_TOKEN.sub(_pact_python_replace, text)
