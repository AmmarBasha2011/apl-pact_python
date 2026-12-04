# مكتبة pact_python للغة APL

مكتبة pact للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pact`.

## التثبيت

```
عمار مكتبة تحميل pact_python
```

أو من داخل مشروعك:

```apl
استورد pact
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pact`، فلازم تكون متسطبة:

```
pip install pact-python
```

## الكلمات اللي بتضيفها

**158 عنصراً عربياً** (الدوال: 148، الثوابت: 10).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `باكت_أنواع_حالة_هاندلير_ارجس` | `pact.types.StateHandlerArgs` | دالة |
| `باكت_أنواع_ميساج` | `pact.types.Message` | دالة |
| `باكت_أنواع_ميساج_برودوسير_ارجس` | `pact.types.MessageProducerArgs` | دالة |
| `باكت_أنواع_ونسيت` | `pact.types.Unset` | دالة |
| `باكت_باكت_باكت` | `pact.pact.Pact` | دالة |
| `باكت_باكت_باكت_اكتب_ملف` | `pact.pact.Pact.write_file` | دالة |
| `باكت_باكت_باكت_سيرف` | `pact.pact.Pact.serve` | دالة |
| `باكت_باكت_باكت_سيرفير` | `pact.pact.PactServer` | دالة |
| `باكت_باكت_باكت_سيرفير_اكتب_ملف` | `pact.pact.PactServer.write_file` | دالة |
| `باكت_باكت_باكت_فيريفي` | `pact.pact.Pact.verify` | دالة |
| `باكت_باكت_باكت_وبون_ريسيفينج` | `pact.pact.Pact.upon_receiving` | دالة |
| `باكت_باكت_باكت_وسينج_بلوجين` | `pact.pact.Pact.using_plugin` | دالة |
| `باكت_باكت_باكت_ويث_سبيسيفيكاتيون` | `pact.pact.Pact.with_specification` | دالة |
| `باكت_باكت_باكت_ويث_ميتاداتا` | `pact.pact.Pact.with_metadata` | دالة |
| `باكت_باكت_باكت_ينتيراكتيونس` | `pact.pact.Pact.interactions` | دالة |
| `باكت_بلوجينس_بلوجين_سجل_ينتري` | `pact.plugins.PluginLogEntry` | دالة |
| `باكت_بلوجينس_بلوجين_سجل_ينتري_فروم_قاموس` | `pact.plugins.PluginLogEntry.from_dict` | دالة |
| `باكت_بلوجينس_جلب_لوجس` | `pact.plugins.get_logs` | دالة |
| `باكت_تسجيل_إلى_في_ليفيل` | `pact.logging.to_ffi_level` | دالة |
| `باكت_تسجيل_ضبط_تيست_شغّل_يد` | `pact.logging.set_test_run_id` | دالة |
| `باكت_تسجيل_فروم_في_ليفيل` | `pact.logging.from_ffi_level` | دالة |
| `باكت_تسجيل_فورواردينج_ليفيل` | `pact.logging.forwarding_level` | دالة |
| `باكت_تسجيل_ينسور_ينيتياليسيد` | `pact.logging.ensure_initialised` | دالة |
| `باكت_جينيرات_بروفيدير_حالة` | `pact.generate.provider_state` | دالة |
| `باكت_جينيرات_بولين` | `pact.generate.boolean` | دالة |
| `باكت_جينيرات_تاريخ` | `pact.generate.date` | دالة |
| `باكت_جينيرات_تاريخ_ووقت` | `pact.generate.datetime` | دالة |
| `باكت_جينيرات_تيميستامب` | `pact.generate.timestamp` | دالة |
| `باكت_جينيرات_جينيراتور_جينيريك_جينيراتور` | `pact.generate.generator.GenericGenerator` | دالة |
| `باكت_جينيرات_جينيراتور_جينيريك_جينيراتور_إلى_جينيراتور_جسون` | `pact.generate.generator.GenericGenerator.to_generator_json` | دالة |
| `باكت_جينيرات_جينيراتور_جينيريك_جينيراتور_إلى_ينتيجراتيون_جسون` | `pact.generate.generator.GenericGenerator.to_integration_json` | دالة |
| `باكت_جينيرات_جينيراتور_مجرد_جينيراتور` | `pact.generate.generator.AbstractGenerator` | دالة |
| `باكت_جينيرات_جينيراتور_مجرد_جينيراتور_إلى_جينيراتور_جسون` | `pact.generate.generator.AbstractGenerator.to_generator_json` | دالة |
| `باكت_جينيرات_جينيراتور_مجرد_جينيراتور_إلى_ينتيجراتيون_جسون` | `pact.generate.generator.AbstractGenerator.to_integration_json` | دالة |
| `باكت_جينيرات_ديسيمال` | `pact.generate.decimal` | دالة |
| `باكت_جينيرات_ريجيكس` | `pact.generate.regex` | دالة |
| `باكت_جينيرات_صحيح` | `pact.generate.int` | دالة |
| `باكت_جينيرات_عشري` | `pact.generate.float` | دالة |
| `باكت_جينيرات_منطقي` | `pact.generate.bool` | دالة |
| `باكت_جينيرات_موك_سيرفير_ورل` | `pact.generate.mock_server_url` | دالة |
| `باكت_جينيرات_نص` | `pact.generate.str` | دالة |
| `باكت_جينيرات_نص_2` | `pact.generate.string` | دالة |
| `باكت_جينيرات_هيكس` | `pact.generate.hex` | دالة |
| `باكت_جينيرات_هيكساديسيمال` | `pact.generate.hexadecimal` | دالة |
| `باكت_جينيرات_وقت` | `pact.generate.time` | دالة |
| `باكت_جينيرات_ويد` | `pact.generate.uuid` | دالة |
| `باكت_جينيرات_ينتيجير` | `pact.generate.integer` | دالة |
| `باكت_خطأ_باكت_خطأ` | `pact.error.PactError` | دالة |
| `باكت_خطأ_باكت_فيريفيكاتيون_خطأ` | `pact.error.PactVerificationError` | دالة |
| `باكت_خطأ_بودي_ميسماتش` | `pact.error.BodyMismatch` | دالة |
| `باكت_خطأ_بودي_نوع_ميسماتش` | `pact.error.BodyTypeMismatch` | دالة |
| `باكت_خطأ_جينيريك_ميسماتش` | `pact.error.GenericMismatch` | دالة |
| `باكت_خطأ_ريكويست_ميسماتش` | `pact.error.RequestMismatch` | دالة |
| `باكت_خطأ_ريكويست_نوت_فاوند` | `pact.error.RequestNotFound` | دالة |
| `باكت_خطأ_ستاتوس_ميسماتش` | `pact.error.StatusMismatch` | دالة |
| `باكت_خطأ_كويري_ميسماتش` | `pact.error.QueryMismatch` | دالة |
| `باكت_خطأ_مسار_ميسماتش` | `pact.error.PathMismatch` | دالة |
| `باكت_خطأ_ميتاداتا_ميسماتش` | `pact.error.MetadataMismatch` | دالة |
| `باكت_خطأ_ميثود_ميسماتش` | `pact.error.MethodMismatch` | دالة |
| `باكت_خطأ_ميسماتش` | `pact.error.Mismatch` | دالة |
| `باكت_خطأ_ميسماتش_فروم_قاموس` | `pact.error.Mismatch.from_dict` | دالة |
| `باكت_خطأ_ميسماتشيس_خطأ` | `pact.error.MismatchesError` | دالة |
| `باكت_خطأ_ميسينج_ريكويست` | `pact.error.MissingRequest` | دالة |
| `باكت_خطأ_هيدير_ميسماتش` | `pact.error.HeaderMismatch` | دالة |
| `باكت_خطأ_ينتيراكتيون_فيريفيكاتيون_خطأ` | `pact.error.InteractionVerificationError` | دالة |
| `باكت_طابق_اري_كونتينينج` | `pact.match.array_containing` | دالة |
| `باكت_طابق_بولين` | `pact.match.boolean` | دالة |
| `باكت_طابق_تاريخ` | `pact.match.date` | دالة |
| `باكت_طابق_تاريخ_ووقت` | `pact.match.datetime` | دالة |
| `باكت_طابق_تيميستامب` | `pact.match.timestamp` | دالة |
| `باكت_طابق_ديسيمال` | `pact.match.decimal` | دالة |
| `باكت_طابق_رقم` | `pact.match.number` | دالة |
| `باكت_طابق_ريجيكس` | `pact.match.regex` | دالة |
| `باكت_طابق_صحيح` | `pact.match.int` | دالة |
| `باكت_طابق_عشري` | `pact.match.float` | دالة |
| `باكت_طابق_كونتينت_نوع` | `pact.match.content_type` | دالة |
| `باكت_طابق_لاشيء` | `pact.match.none` | دالة |
| `باكت_طابق_ليك` | `pact.match.like` | دالة |
| `باكت_طابق_ماتشير_اري_يحتوي_ماتشير` | `pact.match.matcher.ArrayContainsMatcher` | دالة |
| `باكت_طابق_ماتشير_اري_يحتوي_ماتشير_إلى_ماتشينج_رول` | `pact.match.matcher.ArrayContainsMatcher.to_matching_rule` | دالة |
| `باكت_طابق_ماتشير_اري_يحتوي_ماتشير_إلى_ينتيجراتيون_جسون` | `pact.match.matcher.ArrayContainsMatcher.to_integration_json` | دالة |
| `باكت_طابق_ماتشير_اند_ماتشير` | `pact.match.matcher.AndMatcher` | دالة |
| `باكت_طابق_ماتشير_اند_ماتشير_إلى_ماتشينج_رول` | `pact.match.matcher.AndMatcher.to_matching_rule` | دالة |
| `باكت_طابق_ماتشير_اند_ماتشير_إلى_ينتيجراتيون_جسون` | `pact.match.matcher.AndMatcher.to_integration_json` | دالة |
| `باكت_طابق_ماتشير_جينيريك_ماتشير` | `pact.match.matcher.GenericMatcher` | دالة |
| `باكت_طابق_ماتشير_جينيريك_ماتشير_إلى_ماتشينج_رول` | `pact.match.matcher.GenericMatcher.to_matching_rule` | دالة |
| `باكت_طابق_ماتشير_جينيريك_ماتشير_إلى_ينتيجراتيون_جسون` | `pact.match.matcher.GenericMatcher.to_integration_json` | دالة |
| `باكت_طابق_ماتشير_ماتشينج_رول_JSON_ينكودير` | `pact.match.matcher.MatchingRuleJSONEncoder` | دالة |
| `باكت_طابق_ماتشير_ماتشينج_رول_JSON_ينكودير_افتراضي` | `pact.match.matcher.MatchingRuleJSONEncoder.default` | دالة |
| `باكت_طابق_ماتشير_مجرد_ماتشير` | `pact.match.matcher.AbstractMatcher` | دالة |
| `باكت_طابق_ماتشير_مجرد_ماتشير_إلى_ماتشينج_رول` | `pact.match.matcher.AbstractMatcher.to_matching_rule` | دالة |
| `باكت_طابق_ماتشير_مجرد_ماتشير_إلى_ينتيجراتيون_جسون` | `pact.match.matcher.AbstractMatcher.to_integration_json` | دالة |
| `باكت_طابق_ماتشير_مجرد_ماتشير_يملك_قيمة` | `pact.match.matcher.AbstractMatcher.has_value` | دالة |
| `باكت_طابق_ماتشير_يتش_قيمة_ماتشير` | `pact.match.matcher.EachValueMatcher` | دالة |
| `باكت_طابق_ماتشير_يتش_قيمة_ماتشير_إلى_ماتشينج_رول` | `pact.match.matcher.EachValueMatcher.to_matching_rule` | دالة |
| `باكت_طابق_ماتشير_يتش_قيمة_ماتشير_إلى_ينتيجراتيون_جسون` | `pact.match.matcher.EachValueMatcher.to_integration_json` | دالة |
| `باكت_طابق_ماتشير_يتش_مفتاح_ماتشير` | `pact.match.matcher.EachKeyMatcher` | دالة |
| `باكت_طابق_ماتشير_يتش_مفتاح_ماتشير_إلى_ماتشينج_رول` | `pact.match.matcher.EachKeyMatcher.to_matching_rule` | دالة |
| `باكت_طابق_ماتشير_يتش_مفتاح_ماتشير_إلى_ينتيجراتيون_جسون` | `pact.match.matcher.EachKeyMatcher.to_integration_json` | دالة |
| `باكت_طابق_ماتشير_ينتيجراتيون_JSON_ينكودير` | `pact.match.matcher.IntegrationJSONEncoder` | دالة |
| `باكت_طابق_ماتشير_ينتيجراتيون_JSON_ينكودير_افتراضي` | `pact.match.matcher.IntegrationJSONEncoder.default` | دالة |
| `باكت_طابق_منطقي` | `pact.match.bool` | دالة |
| `باكت_طابق_نص` | `pact.match.str` | دالة |
| `باكت_طابق_نص_2` | `pact.match.string` | دالة |
| `باكت_طابق_نوع` | `pact.match.type` | دالة |
| `باكت_طابق_نول` | `pact.match.null` | دالة |
| `باكت_طابق_وقت` | `pact.match.time` | دالة |
| `باكت_طابق_ويد` | `pact.match.uuid` | دالة |
| `باكت_طابق_يتش_قيمة_مطابقات` | `pact.match.each_value_matches` | دالة |
| `باكت_طابق_يتش_ليك` | `pact.match.each_like` | دالة |
| `باكت_طابق_يتش_مفتاح_مطابقات` | `pact.match.each_key_matches` | دالة |
| `باكت_طابق_ينتيجير` | `pact.match.integer` | دالة |
| `باكت_طابق_ينكلوديس` | `pact.match.includes` | دالة |
| `باكت_فيريفير_بروكير_سيليكتور_بويلدير` | `pact.verifier.BrokerSelectorBuilder` | دالة |
| `باكت_فيريفير_بروكير_سيليكتور_بويلدير_استثناء_بيندينج` | `pact.verifier.BrokerSelectorBuilder.exclude_pending` | دالة |
| `باكت_فيريفير_بروكير_سيليكتور_بويلدير_استثناء_ويب` | `pact.verifier.BrokerSelectorBuilder.exclude_wip` | دالة |
| `باكت_فيريفير_بروكير_سيليكتور_بويلدير_بروفيدير_برانتش` | `pact.verifier.BrokerSelectorBuilder.provider_branch` | دالة |
| `باكت_فيريفير_بروكير_سيليكتور_بويلدير_بروفيدير_تاجس` | `pact.verifier.BrokerSelectorBuilder.provider_tags` | دالة |
| `باكت_فيريفير_بروكير_سيليكتور_بويلدير_بويلد` | `pact.verifier.BrokerSelectorBuilder.build` | دالة |
| `باكت_فيريفير_بروكير_سيليكتور_بويلدير_تضمين_بيندينج` | `pact.verifier.BrokerSelectorBuilder.include_pending` | دالة |
| `باكت_فيريفير_بروكير_سيليكتور_بويلدير_تضمين_ويب_سينك` | `pact.verifier.BrokerSelectorBuilder.include_wip_since` | دالة |
| `باكت_فيريفير_بروكير_سيليكتور_بويلدير_كونسومير_تاجس` | `pact.verifier.BrokerSelectorBuilder.consumer_tags` | دالة |
| `باكت_فيريفير_بروكير_سيليكتور_بويلدير_كونسومير_فيرسيون` | `pact.verifier.BrokerSelectorBuilder.consumer_version` | دالة |
| `باكت_فيريفير_بروكير_سيليكتور_بويلدير_كونسومير_فيرسيونس` | `pact.verifier.BrokerSelectorBuilder.consumer_versions` | دالة |
| `باكت_فيريفير_فيريفير` | `pact.verifier.Verifier` | دالة |
| `باكت_فيريفير_فيريفير_أضف_ترانسبورت` | `pact.verifier.Verifier.add_transport` | دالة |
| `باكت_فيريفير_فيريفير_أضف_ساورك` | `pact.verifier.Verifier.add_source` | دالة |
| `باكت_فيريفير_فيريفير_أضف_كوستوم_هيدير` | `pact.verifier.Verifier.add_custom_header` | دالة |
| `باكت_فيريفير_فيريفير_أضف_كوستوم_هيديرس` | `pact.verifier.Verifier.add_custom_headers` | دالة |
| `باكت_فيريفير_فيريفير_اوتبوت` | `pact.verifier.Verifier.output` | دالة |
| `باكت_فيريفير_فيريفير_بروكير_ساورك` | `pact.verifier.Verifier.broker_source` | دالة |
| `باكت_فيريفير_فيريفير_حالة_هاندلير` | `pact.verifier.Verifier.state_handler` | دالة |
| `باكت_فيريفير_فيريفير_ديسابل_سل_فيريفيكاتيون` | `pact.verifier.Verifier.disable_ssl_verification` | دالة |
| `باكت_فيريفير_فيريفير_صفّي` | `pact.verifier.Verifier.filter` | دالة |
| `باكت_فيريفير_فيريفير_صفّي_كونسوميرس` | `pact.verifier.Verifier.filter_consumers` | دالة |
| `باكت_فيريفير_فيريفير_ضبط_بوبليش_خيارات` | `pact.verifier.Verifier.set_publish_options` | دالة |
| `باكت_فيريفير_فيريفير_ضبط_خطأ_عند_يمبتي_باكت` | `pact.verifier.Verifier.set_error_on_empty_pact` | دالة |
| `باكت_فيريفير_فيريفير_ضبط_ريكويست_مهلة` | `pact.verifier.Verifier.set_request_timeout` | دالة |
| `باكت_فيريفير_فيريفير_ضبط_كولاوريد_اوتبوت` | `pact.verifier.Verifier.set_coloured_output` | دالة |
| `باكت_فيريفير_فيريفير_فولو_ريديريكتس` | `pact.verifier.Verifier.follow_redirects` | دالة |
| `باكت_فيريفير_فيريفير_فيريفي` | `pact.verifier.Verifier.verify` | دالة |
| `باكت_فيريفير_فيريفير_لوجس_فور_بروفيدير` | `pact.verifier.Verifier.logs_for_provider` | دالة |
| `باكت_فيريفير_فيريفير_ميساج_هاندلير` | `pact.verifier.Verifier.message_handler` | دالة |
| `باكت_كسمل_بودي` | `pact.xml.body` | دالة |
| `باكت_كسمل_كسمل_يليمينت` | `pact.xml.XmlElement` | دالة |
| `باكت_كسمل_كسمل_يليمينت_إلى_سيرياليزابل_قاموس` | `pact.xml.XmlElement.to_serializable_dict` | دالة |
| `باكت_كسمل_كسمل_يليمينت_يتش` | `pact.xml.XmlElement.each` | دالة |
| `باكت_كسمل_يليمينت` | `pact.xml.element` | دالة |
| `باكت_TYPE_تشيكينج` | `pact.TYPE_CHECKING` | ثابت |
| `باكت_باكت_TYPE_تشيكينج` | `pact.pact.TYPE_CHECKING` | ثابت |
| `باكت_بلوجينس_TYPE_تشيكينج` | `pact.plugins.TYPE_CHECKING` | ثابت |
| `باكت_تسجيل_TRACE` | `pact.logging.TRACE` | ثابت |
| `باكت_تسجيل_TYPE_تشيكينج` | `pact.logging.TYPE_CHECKING` | ثابت |
| `باكت_تسجيل_افتراضي_LEVEL` | `pact.logging.DEFAULT_LEVEL` | ثابت |
| `باكت_جينيرات_TYPE_تشيكينج` | `pact.generate.TYPE_CHECKING` | ثابت |
| `باكت_جينيرات_جينيراتور_TYPE_تشيكينج` | `pact.generate.generator.TYPE_CHECKING` | ثابت |
| `باكت_طابق_TYPE_تشيكينج` | `pact.match.TYPE_CHECKING` | ثابت |
| `باكت_فيريفير_TYPE_تشيكينج` | `pact.verifier.TYPE_CHECKING` | ثابت |
