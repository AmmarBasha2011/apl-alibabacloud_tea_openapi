"""مولّد تلقائياً — مكتبة alibabacloud_tea_openapi لـ APL.

مكتبة alibabacloud_tea_openapi للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية alibabacloud_tea_openapi، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ALIBABACLOUD_TEA_OPENAPI_FUNCS = {
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_سم_3_CF": "alibabacloud_tea_openapi.sm3.CF",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_سم_3_FF_ج": "alibabacloud_tea_openapi.sm3.FF_j",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_سم_3_GG_ج": "alibabacloud_tea_openapi.sm3.GG_j",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_سم_3_P_0": "alibabacloud_tea_openapi.sm3.P_0",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_سم_3_P_1": "alibabacloud_tea_openapi.sm3.P_1",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_سم_3_إلى_بيت_اري": "alibabacloud_tea_openapi.sm3.to_byte_array",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_سم_3_دوّر_يسار": "alibabacloud_tea_openapi.sm3.rotate_left",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_سم_3_سم_3": "alibabacloud_tea_openapi.sm3.Sm3",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_سم_3_سم_3_انسخ": "alibabacloud_tea_openapi.sm3.Sm3.copy",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_سم_3_سم_3_حدّث": "alibabacloud_tea_openapi.sm3.Sm3.update",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_سم_3_سم_3_ديجيست": "alibabacloud_tea_openapi.sm3.Sm3.digest",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_سم_3_سم_3_هيكسديجيست": "alibabacloud_tea_openapi.sm3.Sm3.hexdigest",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_سم_3_هاش_سم_3": "alibabacloud_tea_openapi.sm3.hash_sm3",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_سم_3_هاش_مسج": "alibabacloud_tea_openapi.sm3.hash_msg",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_كلينت_كلينت": "alibabacloud_tea_openapi.client.Client",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_كلينت_كلينت_استدعاء_ابي": "alibabacloud_tea_openapi.client.Client.call_api",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_كلينت_كلينت_استدعاء_ابي_اسينك": "alibabacloud_tea_openapi.client.Client.call_api_async",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_كلينت_كلينت_استدعاء_سيبي": "alibabacloud_tea_openapi.client.Client.call_sseapi",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_كلينت_كلينت_استدعاء_سيبي_اسينك": "alibabacloud_tea_openapi.client.Client.call_sseapi_async",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_كلينت_كلينت_افتراضي_أي": "alibabacloud_tea_openapi.client.Client.default_any",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_كلينت_كلينت_بوست_وسوبجيكت_ويث_ورل": "alibabacloud_tea_openapi.client.Client.post_ossobject_with_url",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_كلينت_كلينت_بوست_وسوبجيكت_ويث_ورل_اسينك": "alibabacloud_tea_openapi.client.Client.post_ossobject_with_url_async",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_كلينت_كلينت_تشيك_إعداد": "alibabacloud_tea_openapi.client.Client.check_config",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_كلينت_كلينت_جلب_اكسيس_دينيد_ديتيل": "alibabacloud_tea_openapi.client.Client.get_access_denied_detail",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_كلينت_كلينت_جلب_اكسيس_مفتاح_سيكريت": "alibabacloud_tea_openapi.client.Client.get_access_key_secret",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_كلينت_كلينت_جلب_اكسيس_مفتاح_سيكريت_اسينك": "alibabacloud_tea_openapi.client.Client.get_access_key_secret_async",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_كلينت_كلينت_جلب_اكسيس_مفتاح_يد": "alibabacloud_tea_openapi.client.Client.get_access_key_id",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_كلينت_كلينت_جلب_اكسيس_مفتاح_يد_اسينك": "alibabacloud_tea_openapi.client.Client.get_access_key_id_async",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_كلينت_كلينت_جلب_بيرير_توكين": "alibabacloud_tea_openapi.client.Client.get_bearer_token",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_كلينت_كلينت_جلب_بيرير_توكين_اسينك": "alibabacloud_tea_openapi.client.Client.get_bearer_token_async",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_كلينت_كلينت_جلب_ربك_هيديرس": "alibabacloud_tea_openapi.client.Client.get_rpc_headers",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_كلينت_كلينت_جلب_سيكوريتي_توكين": "alibabacloud_tea_openapi.client.Client.get_security_token",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_كلينت_كلينت_جلب_سيكوريتي_توكين_اسينك": "alibabacloud_tea_openapi.client.Client.get_security_token_async",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_كلينت_كلينت_جلب_نوع": "alibabacloud_tea_openapi.client.Client.get_type",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_كلينت_كلينت_جلب_نوع_اسينك": "alibabacloud_tea_openapi.client.Client.get_type_async",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_كلينت_كلينت_جلب_وسبريفات_ورل": "alibabacloud_tea_openapi.client.Client.get_ossprivate_url",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_كلينت_كلينت_دو_ربكريكويست": "alibabacloud_tea_openapi.client.Client.do_rpcrequest",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_كلينت_كلينت_دو_ربكريكويست_اسينك": "alibabacloud_tea_openapi.client.Client.do_rpcrequest_async",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_كلينت_كلينت_دو_روريكويست": "alibabacloud_tea_openapi.client.Client.do_roarequest",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_كلينت_كلينت_دو_روريكويست_اسينك": "alibabacloud_tea_openapi.client.Client.do_roarequest_async",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_كلينت_كلينت_دو_روريكويست_ويث_فورم": "alibabacloud_tea_openapi.client.Client.do_roarequest_with_form",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_كلينت_كلينت_دو_روريكويست_ويث_فورم_اسينك": "alibabacloud_tea_openapi.client.Client.do_roarequest_with_form_async",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_كلينت_كلينت_دو_ريكويست": "alibabacloud_tea_openapi.client.Client.do_request",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_كلينت_كلينت_دو_ريكويست_اسينك": "alibabacloud_tea_openapi.client.Client.do_request_async",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_كلينت_كلينت_ضبط_جاتيوي_كلينت": "alibabacloud_tea_openapi.client.Client.set_gateway_client",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_كلينت_كلينت_ضبط_ربك_هيديرس": "alibabacloud_tea_openapi.client.Client.set_rpc_headers",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_كلينت_كلينت_يكسيكوت": "alibabacloud_tea_openapi.client.Client.execute",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_كلينت_كلينت_يكسيكوت_اسينك": "alibabacloud_tea_openapi.client.Client.execute_async",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_وتيلس_إلى_نص": "alibabacloud_tea_openapi.utils.to_str",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_وتيلس_جلب_كانونيكال_كويري_نص": "alibabacloud_tea_openapi.utils.get_canonical_query_string",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_وتيلس_جلب_كانونيكاليزيد_هيديرس": "alibabacloud_tea_openapi.utils.get_canonicalized_headers",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_وتيلس_رسا_سيجن": "alibabacloud_tea_openapi.utils.rsa_sign",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_وتيلس_سيجناتور_ميثود": "alibabacloud_tea_openapi.utils.signature_method",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_وتيلس_وتيلس": "alibabacloud_tea_openapi.utils.Utils",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_وتيلس_وتيلس_إلى_اري": "alibabacloud_tea_openapi.utils.Utils.to_array",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_وتيلس_وتيلس_إلى_فورم": "alibabacloud_tea_openapi.utils.Utils.to_form",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_وتيلس_وتيلس_ابلي_إعادة_محاولة_هيديرس": "alibabacloud_tea_openapi.utils.Utils.apply_retry_headers",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_وتيلس_وتيلس_اري_إلى_نص_ويث_سبيسيفيد_ستيل": "alibabacloud_tea_openapi.utils.Utils.array_to_string_with_specified_style",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_وتيلس_وتيلس_انيفي_طبّق_قيمة": "alibabacloud_tea_openapi.utils.Utils.anyify_map_value",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_وتيلس_وتيلس_بارس_إلى_طبّق": "alibabacloud_tea_openapi.utils.Utils.parse_to_map",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_وتيلس_وتيلس_جلب_اوثوريزاتيون": "alibabacloud_tea_openapi.utils.Utils.get_authorization",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_وتيلس_وتيلس_جلب_تاريخ_وتكسترينج": "alibabacloud_tea_openapi.utils.Utils.get_date_utcstring",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_وتيلس_وتيلس_جلب_تيميستامب": "alibabacloud_tea_openapi.utils.Utils.get_timestamp",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_وتيلس_وتيلس_جلب_ثروتلينج_وقت_يسار": "alibabacloud_tea_openapi.utils.Utils.get_throttling_time_left",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_وتيلس_وتيلس_جلب_ربكسيجناتور": "alibabacloud_tea_openapi.utils.Utils.get_rpcsignature",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_وتيلس_وتيلس_جلب_روسيجناتور": "alibabacloud_tea_openapi.utils.Utils.get_roasignature",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_وتيلس_وتيلس_جلب_نص_إلى_سيجن": "alibabacloud_tea_openapi.utils.Utils.get_string_to_sign",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_وتيلس_وتيلس_جلب_نونك": "alibabacloud_tea_openapi.utils.Utils.get_nonce",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_وتيلس_وتيلس_جلب_وسير_اجينت": "alibabacloud_tea_openapi.utils.Utils.get_user_agent",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_وتيلس_وتيلس_جلب_يندبوينت": "alibabacloud_tea_openapi.utils.Utils.get_endpoint",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_وتيلس_وتيلس_جلب_يندبوينت_روليس": "alibabacloud_tea_openapi.utils.Utils.get_endpoint_rules",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_وتيلس_وتيلس_جلب_ينكود_بارام": "alibabacloud_tea_openapi.utils.Utils.get_encode_param",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_وتيلس_وتيلس_جلب_ينكود_مسار": "alibabacloud_tea_openapi.utils.Utils.get_encode_path",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_وتيلس_وتيلس_سترينجيفي_طبّق_قيمة": "alibabacloud_tea_openapi.utils.Utils.stringify_map_value",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_وتيلس_وتيلس_طبّق_إلى_فلات_ستيل": "alibabacloud_tea_openapi.utils.Utils.map_to_flat_style",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_وتيلس_وتيلس_فلات_طبّق": "alibabacloud_tea_openapi.utils.Utils.flat_map",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_وتيلس_وتيلس_كونفيرت": "alibabacloud_tea_openapi.utils.Utils.convert",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_وتيلس_وتيلس_كويري": "alibabacloud_tea_openapi.utils.Utils.query",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_وتيلس_وتيلس_هاش": "alibabacloud_tea_openapi.utils.Utils.hash",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_وتيلس_وتيلس_هيكس_ينكود": "alibabacloud_tea_openapi.utils.Utils.hex_encode",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_ويبسوكيت_وتيلس_اواب_اواب_ويب_سوكيت_هاندلير": "alibabacloud_tea_openapi.websocket_utils.awap.AwapWebSocketHandler",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_ويبسوكيت_وتيلس_اواب_اواب_ويب_سوكيت_هاندلير_هاندل_اواب_ميساج": "alibabacloud_tea_openapi.websocket_utils.awap.AwapWebSocketHandler.handle_awap_message",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_ويبسوكيت_وتيلس_اواب_بارس_اواب_ميساج": "alibabacloud_tea_openapi.websocket_utils.awap.parse_awap_message",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_ويبسوكيت_وتيلس_اواب_بويلد_اواب_ميساج_بيناري": "alibabacloud_tea_openapi.websocket_utils.awap.build_awap_message_binary",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_ويبسوكيت_وتيلس_اواب_بويلد_اواب_ميساج_نص": "alibabacloud_tea_openapi.websocket_utils.awap.build_awap_message_text",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_ويبسوكيت_وتيلس_اواب_جديد_اواب_ميساج": "alibabacloud_tea_openapi.websocket_utils.awap.new_awap_message",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_ويبسوكيت_وتيلس_اواب_ويث_نوع": "alibabacloud_tea_openapi.websocket_utils.awap.with_type",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_ويبسوكيت_وتيلس_اواب_ويث_هيدير": "alibabacloud_tea_openapi.websocket_utils.awap.with_header",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_ويبسوكيت_وتيلس_اواب_ويث_يد": "alibabacloud_tea_openapi.websocket_utils.awap.with_id",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_ويبسوكيت_وتيلس_جينيرال_بارس_جينيرال_ميساج": "alibabacloud_tea_openapi.websocket_utils.general.parse_general_message",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_ويبسوكيت_وتيلس_جينيرال_جديد_جينيرال_ميساج": "alibabacloud_tea_openapi.websocket_utils.general.new_general_message",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_ويبسوكيت_وتيلس_جينيرال_جينيرال_ميساج_إلى_جسون": "alibabacloud_tea_openapi.websocket_utils.general.general_message_to_json",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_ويبسوكيت_وتيلس_جينيرال_جينيرال_ويب_سوكيت_هاندلير": "alibabacloud_tea_openapi.websocket_utils.general.GeneralWebSocketHandler",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_ويبسوكيت_وتيلس_جينيرال_جينيرال_ويب_سوكيت_هاندلير_هاندل_جينيرال_ميساج": "alibabacloud_tea_openapi.websocket_utils.general.GeneralWebSocketHandler.handle_general_message",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_ويبسوكيت_وتيلس_كلينت_جديد_ويبسوكيت_كلينت": "alibabacloud_tea_openapi.websocket_utils.client.new_websocket_client",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_ويبسوكيت_وتيلس_كلينت_كلينت": "alibabacloud_tea_openapi.websocket_utils.client.Client",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_ويبسوكيت_وتيلس_كلينت_كلينت_إنشاء_ويب_سوكيت_كلينت": "alibabacloud_tea_openapi.websocket_utils.client.Client.create_web_socket_client",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_ويبسوكيت_وتيلس_كلينت_ويب_سوكيت_كلينت": "alibabacloud_tea_openapi.websocket_utils.client.WebSocketClient",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_ويبسوكيت_وتيلس_كلينت_ويب_سوكيت_كلينت_أغلق": "alibabacloud_tea_openapi.websocket_utils.client.WebSocketClient.close",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_ويبسوكيت_وتيلس_كلينت_ويب_سوكيت_كلينت_إنشاء_ويبسوكيت_كلينت": "alibabacloud_tea_openapi.websocket_utils.client.WebSocketClient.create_websocket_client",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_ويبسوكيت_وتيلس_كلينت_ويب_سوكيت_كلينت_جلب_ريسبونس": "alibabacloud_tea_openapi.websocket_utils.client.WebSocketClient.get_response",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_ويبسوكيت_وتيلس_كلينت_ويب_سوكيت_كلينت_جلب_سيسيون_معلومات": "alibabacloud_tea_openapi.websocket_utils.client.WebSocketClient.get_session_info",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_ويبسوكيت_وتيلس_كلينت_ويب_سوكيت_كلينت_ديسكونيكت": "alibabacloud_tea_openapi.websocket_utils.client.WebSocketClient.disconnect",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_ويبسوكيت_وتيلس_كلينت_ويب_سوكيت_كلينت_ريكونيكت": "alibabacloud_tea_openapi.websocket_utils.client.WebSocketClient.reconnect",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_ويبسوكيت_وتيلس_كلينت_ويب_سوكيت_كلينت_ريكونيكت_جراسيفولي": "alibabacloud_tea_openapi.websocket_utils.client.WebSocketClient.reconnect_gracefully",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_ويبسوكيت_وتيلس_كلينت_ويب_سوكيت_كلينت_سيند_اواب_بيناري_ميساج": "alibabacloud_tea_openapi.websocket_utils.client.WebSocketClient.send_awap_binary_message",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_ويبسوكيت_وتيلس_كلينت_ويب_سوكيت_كلينت_سيند_اواب_ريكويست_ويث_اك": "alibabacloud_tea_openapi.websocket_utils.client.WebSocketClient.send_awap_request_with_ack",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_ويبسوكيت_وتيلس_كلينت_ويب_سوكيت_كلينت_سيند_اواب_نص_ميساج": "alibabacloud_tea_openapi.websocket_utils.client.WebSocketClient.send_awap_text_message",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_ويبسوكيت_وتيلس_كلينت_ويب_سوكيت_كلينت_سيند_جينيرال_بيناري_ميساج": "alibabacloud_tea_openapi.websocket_utils.client.WebSocketClient.send_general_binary_message",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_ويبسوكيت_وتيلس_كلينت_ويب_سوكيت_كلينت_سيند_جينيرال_نص_ميساج": "alibabacloud_tea_openapi.websocket_utils.client.WebSocketClient.send_general_text_message",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_ويبسوكيت_وتيلس_كلينت_ويب_سوكيت_كلينت_سيند_راو_اواب_بيناري_ميساج": "alibabacloud_tea_openapi.websocket_utils.client.WebSocketClient.send_raw_awap_binary_message",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_ويبسوكيت_وتيلس_كلينت_ويب_سوكيت_كلينت_سيند_راو_اواب_بيناري_ميساج_ويث_يد": "alibabacloud_tea_openapi.websocket_utils.client.WebSocketClient.send_raw_awap_binary_message_with_id",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_ويبسوكيت_وتيلس_كلينت_ويب_سوكيت_كلينت_سيند_راو_اواب_نص_ميساج": "alibabacloud_tea_openapi.websocket_utils.client.WebSocketClient.send_raw_awap_text_message",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_ويبسوكيت_وتيلس_كلينت_ويب_سوكيت_كلينت_سيند_راو_اواب_نص_ميساج_ويث_يد": "alibabacloud_tea_openapi.websocket_utils.client.WebSocketClient.send_raw_awap_text_message_with_id",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_ويبسوكيت_وتيلس_كلينت_ويب_سوكيت_كلينت_سيند_ريكويست": "alibabacloud_tea_openapi.websocket_utils.client.WebSocketClient.send_request",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_ويبسوكيت_وتيلس_كلينت_ويب_سوكيت_كلينت_فاليدات": "alibabacloud_tea_openapi.websocket_utils.client.WebSocketClient.validate",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_ويبسوكيت_وتيلس_كلينت_ويب_سوكيت_كلينت_كومبليت_ريكويست": "alibabacloud_tea_openapi.websocket_utils.client.WebSocketClient.complete_request",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_ويبسوكيت_وتيلس_كلينت_ويب_سوكيت_كلينت_هل_كونيكتيد": "alibabacloud_tea_openapi.websocket_utils.client.WebSocketClient.is_connected",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_ويبسوكيت_وتيلس_هاندلير_تدفق_هاندلير": "alibabacloud_tea_openapi.websocket_utils.handler.StreamHandler",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_ويبسوكيت_وتيلس_هاندلير_تدفق_هاندلير_بعد_كونيكتيون_كلوسيد": "alibabacloud_tea_openapi.websocket_utils.handler.StreamHandler.after_connection_closed",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_ويبسوكيت_وتيلس_هاندلير_تدفق_هاندلير_بعد_كونيكتيون_يستابليشيد": "alibabacloud_tea_openapi.websocket_utils.handler.StreamHandler.after_connection_established",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_ويبسوكيت_وتيلس_هاندلير_تدفق_هاندلير_هاندل_خطأ": "alibabacloud_tea_openapi.websocket_utils.handler.StreamHandler.handle_error",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_ويبسوكيت_وتيلس_هاندلير_تدفق_هاندلير_هاندل_راو_ميساج": "alibabacloud_tea_openapi.websocket_utils.handler.StreamHandler.handle_raw_message",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_ينتيرنال_وسيراجينت_كلينت": "alibabacloud_tea_openapi.internal.useragent.Client",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_ينتيرنال_وسيراجينت_كلينت_ابلي_وسير_اجينت": "alibabacloud_tea_openapi.internal.useragent.Client.apply_user_agent",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_ينتيرنال_وسيراجينت_كلينت_ابلي_وسير_اجينت_فور_اوث_نوع_ويث_سنابشوت": "alibabacloud_tea_openapi.internal.useragent.Client.apply_user_agent_for_auth_type_with_snapshot",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_ينتيرنال_وسيراجينت_كلينت_جلب_وسير_اجينت_قيمة": "alibabacloud_tea_openapi.internal.useragent.Client.get_user_agent_value",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_ينتيرنال_وسيراجينت_كلينت_كريدينتيال_سنابشوت": "alibabacloud_tea_openapi.internal.useragent.Client.credential_snapshot",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_ينتيرنال_وسيراجينت_كلينت_كريدينتيال_سنابشوت_اسينك": "alibabacloud_tea_openapi.internal.useragent.Client.credential_snapshot_async",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_ينتيرنال_وسيراجينت_كلينت_كريدينتيال_سنابشوت_نوع": "alibabacloud_tea_openapi.internal.useragent.Client.credential_snapshot_type",
    "علي_بابا_كلود_تي_اوپن_اي_بي_اي_ينتيرنال_وسيراجينت_كلينت_كريدينتيال_موديل_مسار": "alibabacloud_tea_openapi.internal.useragent.Client.credential_model_path",
}

ALIBABACLOUD_TEA_OPENAPI_CONSTS = {
}

IMPORT_MODULES = ['alibabacloud_tea_openapi', 'alibabacloud_tea_openapi.client', 'alibabacloud_tea_openapi.internal.useragent', 'alibabacloud_tea_openapi.sm3', 'alibabacloud_tea_openapi.utils', 'alibabacloud_tea_openapi.websocket_utils.awap', 'alibabacloud_tea_openapi.websocket_utils.client', 'alibabacloud_tea_openapi.websocket_utils.general', 'alibabacloud_tea_openapi.websocket_utils.handler']
IMPORT_CHECK = r"(?<![\w.])(?:alibabacloud_tea_openapi)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ALIBABACLOUD_TEA_OPENAPI_HELP = [
    "# alibabacloud_tea_openapi - مكتبة alibabacloud_tea_openapi للغة APL",
]

_ALIBABACLOUD_TEA_OPENAPI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _alibabacloud_tea_openapi_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ALIBABACLOUD_TEA_OPENAPI_CONSTS:
        return ALIBABACLOUD_TEA_OPENAPI_CONSTS[word]
    if word in ALIBABACLOUD_TEA_OPENAPI_FUNCS:
        return ALIBABACLOUD_TEA_OPENAPI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ALIBABACLOUD_TEA_OPENAPI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ALIBABACLOUD_TEA_OPENAPI_TOKEN.sub(_alibabacloud_tea_openapi_replace, text)
