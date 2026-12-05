"""مولّد تلقائياً — مكتبة locust_plugins لـ APL.

مكتبة locust_plugins للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية locust_plugins، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LOCUST_PLUGINS_FUNCS = {
    "لوكوست_بلوجينس_أضف_ارجومينتس": "locust_plugins.add_arguments",
    "لوكوست_بلوجينس_انتظار_وقت_كونستانت_إجمالي_باسينج": "locust_plugins.wait_time.constant_total_pacing",
    "لوكوست_بلوجينس_انتظار_وقت_كونستانت_إجمالي_يبس": "locust_plugins.wait_time.constant_total_ips",
    "لوكوست_بلوجينس_انتظار_وقت_كويتينج": "locust_plugins.wait_time.quitting",
    "لوكوست_بلوجينس_ترانساكتيون_ماناجير_ترانساكتيون_ماناجير": "locust_plugins.transaction_manager.TransactionManager",
    "لوكوست_بلوجينس_ترانساكتيون_ماناجير_ترانساكتيون_ماناجير_بدء_ترانساكتيون": "locust_plugins.transaction_manager.TransactionManager.start_transaction",
    "لوكوست_بلوجينس_ترانساكتيون_ماناجير_ترانساكتيون_ماناجير_عند_لوكوست_ينيت": "locust_plugins.transaction_manager.TransactionManager.on_locust_init",
    "لوكوست_بلوجينس_ترانساكتيون_ماناجير_ترانساكتيون_ماناجير_نهاية_ترانساكتيون": "locust_plugins.transaction_manager.TransactionManager.end_transaction",
    "لوكوست_بلوجينس_دو_تشيكس": "locust_plugins.do_checks",
    "لوكوست_بلوجينس_ديستريبوتور_ديستريبوتور": "locust_plugins.distributor.Distributor",
    "لوكوست_بلوجينس_ضبط_وب_ليميتس": "locust_plugins.set_up_limits",
    "لوكوست_بلوجينس_عند_لوكوست_ينيت": "locust_plugins.on_locust_init",
    "لوكوست_بلوجينس_كسفريدير_CSV_ريدير": "locust_plugins.csvreader.CSVReader",
    "لوكوست_بلوجينس_كسفريدير_CSV_قاموس_ريدير": "locust_plugins.csvreader.CSVDictReader",
    "لوكوست_بلوجينس_كونيكتيون_بولس_ريكويست_بول": "locust_plugins.connection_pools.RequestPool",
    "لوكوست_بلوجينس_كونيكتيون_بولس_ريكويست_بول_احذف": "locust_plugins.connection_pools.RequestPool.delete",
    "لوكوست_بلوجينس_كونيكتيون_بولس_ريكويست_بول_باتش": "locust_plugins.connection_pools.RequestPool.patch",
    "لوكوست_بلوجينس_كونيكتيون_بولس_ريكويست_بول_بوت": "locust_plugins.connection_pools.RequestPool.put",
    "لوكوست_بلوجينس_كونيكتيون_بولس_ريكويست_بول_بوست": "locust_plugins.connection_pools.RequestPool.post",
    "لوكوست_بلوجينس_كونيكتيون_بولس_ريكويست_بول_جلب": "locust_plugins.connection_pools.RequestPool.get",
    "لوكوست_بلوجينس_كونيكتيون_بولس_ريكويست_بول_خيارات": "locust_plugins.connection_pools.RequestPool.options",
    "لوكوست_بلوجينس_كونيكتيون_بولس_ريكويست_بول_رأس": "locust_plugins.connection_pools.RequestPool.head",
    "لوكوست_بلوجينس_كونيكتيون_بولس_ريكويست_بول_رينام_ريكويست": "locust_plugins.connection_pools.RequestPool.rename_request",
    "لوكوست_بلوجينس_كونيكتيون_بولس_فاست_هتب_بول": "locust_plugins.connection_pools.FastHttpPool",
    "لوكوست_بلوجينس_كونيكتيون_بولس_فاست_هتب_بول_احذف": "locust_plugins.connection_pools.FastHttpPool.delete",
    "لوكوست_بلوجينس_كونيكتيون_بولس_فاست_هتب_بول_باتش": "locust_plugins.connection_pools.FastHttpPool.patch",
    "لوكوست_بلوجينس_كونيكتيون_بولس_فاست_هتب_بول_بوت": "locust_plugins.connection_pools.FastHttpPool.put",
    "لوكوست_بلوجينس_كونيكتيون_بولس_فاست_هتب_بول_بوست": "locust_plugins.connection_pools.FastHttpPool.post",
    "لوكوست_بلوجينس_كونيكتيون_بولس_فاست_هتب_بول_جلب": "locust_plugins.connection_pools.FastHttpPool.get",
    "لوكوست_بلوجينس_كونيكتيون_بولس_فاست_هتب_بول_خيارات": "locust_plugins.connection_pools.FastHttpPool.options",
    "لوكوست_بلوجينس_كونيكتيون_بولس_فاست_هتب_بول_رأس": "locust_plugins.connection_pools.FastHttpPool.head",
    "لوكوست_بلوجينس_كونيكتيون_بولس_فاست_هتب_بول_رينام_ريكويست": "locust_plugins.connection_pools.FastHttpPool.rename_request",
    "لوكوست_بلوجينس_كونيكتيون_بولس_فورك_جديد_ريكويست_وبج": "locust_plugins.connection_pools.ForceNewRequestObj",
    "لوكوست_بلوجينس_كونيكتيون_بولس_فورك_جديد_ريكويست_وبج_احذف": "locust_plugins.connection_pools.ForceNewRequestObj.delete",
    "لوكوست_بلوجينس_كونيكتيون_بولس_فورك_جديد_ريكويست_وبج_باتش": "locust_plugins.connection_pools.ForceNewRequestObj.patch",
    "لوكوست_بلوجينس_كونيكتيون_بولس_فورك_جديد_ريكويست_وبج_بوت": "locust_plugins.connection_pools.ForceNewRequestObj.put",
    "لوكوست_بلوجينس_كونيكتيون_بولس_فورك_جديد_ريكويست_وبج_بوست": "locust_plugins.connection_pools.ForceNewRequestObj.post",
    "لوكوست_بلوجينس_كونيكتيون_بولس_فورك_جديد_ريكويست_وبج_جلب": "locust_plugins.connection_pools.ForceNewRequestObj.get",
    "لوكوست_بلوجينس_كونيكتيون_بولس_فورك_جديد_ريكويست_وبج_خيارات": "locust_plugins.connection_pools.ForceNewRequestObj.options",
    "لوكوست_بلوجينس_كونيكتيون_بولس_فورك_جديد_ريكويست_وبج_رأس": "locust_plugins.connection_pools.ForceNewRequestObj.head",
    "لوكوست_بلوجينس_كونيكتيون_بولس_فورك_جديد_ريكويست_وبج_رينام_ريكويست": "locust_plugins.connection_pools.ForceNewRequestObj.rename_request",
    "لوكوست_بلوجينس_كونيكتيون_بولس_فورك_جديد_فاست_HTTP_وبج": "locust_plugins.connection_pools.ForceNewFastHTTPObj",
    "لوكوست_بلوجينس_كونيكتيون_بولس_فورك_جديد_فاست_HTTP_وبج_احذف": "locust_plugins.connection_pools.ForceNewFastHTTPObj.delete",
    "لوكوست_بلوجينس_كونيكتيون_بولس_فورك_جديد_فاست_HTTP_وبج_باتش": "locust_plugins.connection_pools.ForceNewFastHTTPObj.patch",
    "لوكوست_بلوجينس_كونيكتيون_بولس_فورك_جديد_فاست_HTTP_وبج_بوت": "locust_plugins.connection_pools.ForceNewFastHTTPObj.put",
    "لوكوست_بلوجينس_كونيكتيون_بولس_فورك_جديد_فاست_HTTP_وبج_بوست": "locust_plugins.connection_pools.ForceNewFastHTTPObj.post",
    "لوكوست_بلوجينس_كونيكتيون_بولس_فورك_جديد_فاست_HTTP_وبج_جلب": "locust_plugins.connection_pools.ForceNewFastHTTPObj.get",
    "لوكوست_بلوجينس_كونيكتيون_بولس_فورك_جديد_فاست_HTTP_وبج_خيارات": "locust_plugins.connection_pools.ForceNewFastHTTPObj.options",
    "لوكوست_بلوجينس_كونيكتيون_بولس_فورك_جديد_فاست_HTTP_وبج_رأس": "locust_plugins.connection_pools.ForceNewFastHTTPObj.head",
    "لوكوست_بلوجينس_كونيكتيون_بولس_فورك_جديد_فاست_HTTP_وبج_رينام_ريكويست": "locust_plugins.connection_pools.ForceNewFastHTTPObj.rename_request",
    "لوكوست_بلوجينس_ليستينيرس_إيقاف_وسير_عند_فيل": "locust_plugins.listeners.StopUserOnFail",
    "لوكوست_بلوجينس_ليستينيرس_إيقاف_وسير_عند_فيل_ريكويست": "locust_plugins.listeners.StopUserOnFail.request",
    "لوكوست_بلوجينس_ليستينيرس_جميتير_جميتير_ليستينير": "locust_plugins.listeners.jmeter.JmeterListener",
    "لوكوست_بلوجينس_ليستينيرس_جميتير_جميتير_ليستينير_أضف_نتيجة": "locust_plugins.listeners.jmeter.JmeterListener.add_result",
    "لوكوست_بلوجينس_ليستينيرس_ريستشيدول_تاسك_عند_فيل": "locust_plugins.listeners.RescheduleTaskOnFail",
    "لوكوست_بلوجينس_ليستينيرس_ريستشيدول_تاسك_عند_فيل_ريكويست": "locust_plugins.listeners.RescheduleTaskOnFail.request",
    "لوكوست_بلوجينس_ليستينيرس_شغّل_عند_فيل": "locust_plugins.listeners.RunOnFail",
    "لوكوست_بلوجينس_ليستينيرس_شغّل_عند_فيل_ريكويست": "locust_plugins.listeners.RunOnFail.request",
    "لوكوست_بلوجينس_ليستينيرس_شغّل_عند_وسير_خطأ": "locust_plugins.listeners.RunOnUserError",
    "لوكوست_بلوجينس_ليستينيرس_شغّل_عند_وسير_خطأ_وسير_خطأ": "locust_plugins.listeners.RunOnUserError.user_error",
    "لوكوست_بلوجينس_ليستينيرس_كلاودواتش_ريكويست_نتيجة": "locust_plugins.listeners.cloudwatch.RequestResult",
    "لوكوست_بلوجينس_ليستينيرس_كلاودواتش_ريكويست_نتيجة_ابي_يد": "locust_plugins.listeners.cloudwatch.RequestResult.api_id",
    "لوكوست_بلوجينس_ليستينيرس_كلاودواتش_ريكويست_نتيجة_جلب_كل_ميتريكس": "locust_plugins.listeners.cloudwatch.RequestResult.get_all_metrics",
    "لوكوست_بلوجينس_ليستينيرس_كلاودواتش_ريكويست_نتيجة_جلب_كو_ميتريكس_ريسبونس_حجم_ريكورد": "locust_plugins.listeners.cloudwatch.RequestResult.get_cw_metrics_response_size_record",
    "لوكوست_بلوجينس_ليستينيرس_كلاودواتش_ريكويست_نتيجة_جلب_كو_ميتريكس_ريسبونس_وقت_ريكورد": "locust_plugins.listeners.cloudwatch.RequestResult.get_cw_metrics_response_time_record",
    "لوكوست_بلوجينس_ليستينيرس_كلاودواتش_ريكويست_نتيجة_جلب_كو_ميتريكس_عدد_ريكورد": "locust_plugins.listeners.cloudwatch.RequestResult.get_cw_metrics_count_record",
    "لوكوست_بلوجينس_ليستينيرس_كلاودواتش_ريكويست_نتيجة_جلب_كو_ميتريكس_فيلور_عدد_ريكورد": "locust_plugins.listeners.cloudwatch.RequestResult.get_cw_metrics_failure_count_record",
    "لوكوست_بلوجينس_ليستينيرس_كلاودواتش_ريكويست_نتيجة_جلب_متري_ديمينسيونس": "locust_plugins.listeners.cloudwatch.RequestResult.get_metric_dimensions",
    "لوكوست_بلوجينس_ليستينيرس_كلاودواتش_كلاودواتش_ادابتير": "locust_plugins.listeners.cloudwatch.CloudwatchAdapter",
    "لوكوست_بلوجينس_ليستينيرس_كلاودواتش_كلاودواتش_ادابتير_عند_تيست_إيقاف": "locust_plugins.listeners.cloudwatch.CloudwatchAdapter.on_test_stop",
    "لوكوست_بلوجينس_ليستينيرس_كلاودواتش_كلاودواتش_ادابتير_عند_تيست_بدء": "locust_plugins.listeners.cloudwatch.CloudwatchAdapter.on_test_start",
    "لوكوست_بلوجينس_ليستينيرس_كلاودواتش_كلاودواتش_ادابتير_عند_ريكويست": "locust_plugins.listeners.cloudwatch.CloudwatchAdapter.on_request",
    "لوكوست_بلوجينس_ليستينيرس_كلاودواتش_كلاودواتش_ادابتير_ميتريكس_ناميسباك": "locust_plugins.listeners.cloudwatch.CloudwatchAdapter.metrics_namespace",
    "لوكوست_بلوجينس_ليستينيرس_كويت_عند_فيل": "locust_plugins.listeners.QuitOnFail",
    "لوكوست_بلوجينس_ليستينيرس_كويت_عند_فيل_ريكويست": "locust_plugins.listeners.QuitOnFail.request",
    "لوكوست_بلوجينس_ليستينيرس_يكسيت_عند_فيل": "locust_plugins.listeners.ExitOnFail",
    "لوكوست_بلوجينس_ليستينيرس_يكسيت_عند_فيل_ريكويست": "locust_plugins.listeners.ExitOnFail.request",
    "لوكوست_بلوجينس_ليستينيرس_ينتيروبت_تاسك_عند_فيل": "locust_plugins.listeners.InterruptTaskOnFail",
    "لوكوست_بلوجينس_ليستينيرس_ينتيروبت_تاسك_عند_فيل_ريكويست": "locust_plugins.listeners.InterruptTaskOnFail.request",
    "لوكوست_بلوجينس_مونجوريدير_مجرد_ريدير": "locust_plugins.mongoreader.AbstractReader",
    "لوكوست_بلوجينس_مونجوريدير_مجرد_ريدير_وسير": "locust_plugins.mongoreader.AbstractReader.user",
    "لوكوست_بلوجينس_مونجوريدير_مونجو_LRU_ريدير": "locust_plugins.mongoreader.MongoLRUReader",
    "لوكوست_بلوجينس_مونجوريدير_مونجو_ريدير": "locust_plugins.mongoreader.MongoReader",
    "لوكوست_بلوجينس_مونجوريدير_مونجو_ريدير_وسير": "locust_plugins.mongoreader.MongoReader.user",
    "لوكوست_بلوجينس_مونجوريدير_نو_وسير_استثناء": "locust_plugins.mongoreader.NoUserException",
    "لوكوست_بلوجينس_مونجوريدير_وسير": "locust_plugins.mongoreader.User",
    "لوكوست_بلوجينس_ميسينج_يكسترا": "locust_plugins.missing_extra",
    "لوكوست_بلوجينس_وتيلس_برينت_جسون_عند_ديكود_فيل": "locust_plugins.utils.print_json_on_decode_fail",
    "لوكوست_بلوجينس_وسيرس_ريساورك_فاست_هتب_وسير_ويث_ريساورسيس": "locust_plugins.users.resource.FastHttpUserWithResources",
    "لوكوست_بلوجينس_وسيرس_ريساورك_هتب_وسير_ويث_ريساورسيس": "locust_plugins.users.resource.HttpUserWithResources",
    "لوكوست_بلوجينس_وسيرس_ريساورك_يمبيديد_ريساورك_ماناجير": "locust_plugins.users.resource.EmbeddedResourceManager",
    "لوكوست_بلوجينس_وسيرس_ريساورك_يمبيديد_ريساورك_ماناجير_جلب_يمبيديد_ريساورسيس": "locust_plugins.users.resource.EmbeddedResourceManager.get_embedded_resources",
    "لوكوست_بلوجينس_وسيرس_فتب_فتب_كلينت": "locust_plugins.users.ftp.FtpClient",
    "لوكوست_بلوجينس_وسيرس_فتب_فتب_كلينت_احذف_ملف": "locust_plugins.users.ftp.FtpClient.delete_file",
    "لوكوست_بلوجينس_وسيرس_فتب_فتب_كلينت_تشانج_وركينج_دير": "locust_plugins.users.ftp.FtpClient.change_working_dir",
    "لوكوست_بلوجينس_وسيرس_فتب_فتب_كلينت_دونلود_ملف": "locust_plugins.users.ftp.FtpClient.download_file",
    "لوكوست_بلوجينس_وسيرس_فتب_فتب_كلينت_ديسكونيكت": "locust_plugins.users.ftp.FtpClient.disconnect",
    "لوكوست_بلوجينس_وسيرس_فتب_فتب_كلينت_كونيكت": "locust_plugins.users.ftp.FtpClient.connect",
    "لوكوست_بلوجينس_وسيرس_فتب_فتب_كلينت_وبلود_ملف": "locust_plugins.users.ftp.FtpClient.upload_file",
    "لوكوست_بلوجينس_وسيرس_فتب_فتب_وسير": "locust_plugins.users.ftp.FtpUser",
    "لوكوست_بلوجينس_وسيرس_ويبدريفير_ويب_دريفير_ريسبونس_كونتيكست_ماناجير": "locust_plugins.users.webdriver.WebDriverResponseContextManager",
    "لوكوست_بلوجينس_وسيرس_ويبدريفير_ويب_دريفير_ريسبونس_كونتيكست_ماناجير_سوكسيس": "locust_plugins.users.webdriver.WebDriverResponseContextManager.success",
    "لوكوست_بلوجينس_وسيرس_ويبدريفير_ويب_دريفير_ريسبونس_كونتيكست_ماناجير_فيلور": "locust_plugins.users.webdriver.WebDriverResponseContextManager.failure",
    "لوكوست_بلوجينس_وسيرس_ويبدريفير_ويبدريفير_كلينت": "locust_plugins.users.webdriver.WebdriverClient",
    "لوكوست_بلوجينس_وسيرس_ويبدريفير_ويبدريفير_كلينت_لوكوست_جد_يليمينت": "locust_plugins.users.webdriver.WebdriverClient.locust_find_element",
    "لوكوست_بلوجينس_وسيرس_ويبدريفير_ويبدريفير_وسير": "locust_plugins.users.webdriver.WebdriverUser",
    "لوكوست_بلوجينس_وسيرس_ويبدريفير_ويبدريفير_وسير_امسح": "locust_plugins.users.webdriver.WebdriverUser.clear",
    "لوكوست_بلوجينس_وسيرس_ويبدريفير_ويبدريفير_وسير_امسح_كوكيس": "locust_plugins.users.webdriver.WebdriverUser.clear_cookies",
    "لوكوست_بلوجينس_وسيرس_ويبدريفير_ويبدريفير_وسير_ريكويست": "locust_plugins.users.webdriver.WebdriverUser.request",
    "لوكوست_بلوجينس_وسيرس_ويبدريفير_ويبدريفير_وسير_عند_إيقاف": "locust_plugins.users.webdriver.WebdriverUser.on_stop",
}

LOCUST_PLUGINS_CONSTS = {
    "لوكوست_بلوجينس_انتظار_وقت_IPS_نافذة_SIZE": "locust_plugins.wait_time.IPS_WINDOW_SIZE",
    "لوكوست_بلوجينس_ليستينيرس_كلاودواتش_ريكويست_نتيجة_ستاتوس_سوكسيس": "locust_plugins.listeners.cloudwatch.RequestResult.STATUS_SUCCESS",
    "لوكوست_بلوجينس_ليستينيرس_كلاودواتش_ريكويست_نتيجة_ستاتوس_فيلور": "locust_plugins.listeners.cloudwatch.RequestResult.STATUS_FAILURE",
    "لوكوست_بلوجينس_ليستينيرس_كلاودواتش_كلاودواتش_ادابتير_ريكويستس_BATCH_SIZE": "locust_plugins.listeners.cloudwatch.CloudwatchAdapter.REQUESTS_BATCH_SIZE",
    "لوكوست_بلوجينس_ليستينيرس_كلاودواتش_كلاودواتش_ادابتير_كلاودواتش_ميتريكس_BATCH_SIZE": "locust_plugins.listeners.cloudwatch.CloudwatchAdapter.CLOUDWATCH_METRICS_BATCH_SIZE",
}

IMPORT_MODULES = ['locust_plugins', 'locust_plugins.connection_pools', 'locust_plugins.csvreader', 'locust_plugins.distributor', 'locust_plugins.listeners', 'locust_plugins.listeners.cloudwatch', 'locust_plugins.listeners.jmeter', 'locust_plugins.mongoreader', 'locust_plugins.transaction_manager', 'locust_plugins.users.ftp', 'locust_plugins.users.resource', 'locust_plugins.users.webdriver', 'locust_plugins.utils', 'locust_plugins.wait_time']
IMPORT_CHECK = r"(?<![\w.])(?:locust_plugins)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LOCUST_PLUGINS_HELP = [
    "# locust_plugins - مكتبة locust_plugins للغة APL",
]

_LOCUST_PLUGINS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _locust_plugins_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LOCUST_PLUGINS_CONSTS:
        return LOCUST_PLUGINS_CONSTS[word]
    if word in LOCUST_PLUGINS_FUNCS:
        return LOCUST_PLUGINS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LOCUST_PLUGINS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LOCUST_PLUGINS_TOKEN.sub(_locust_plugins_replace, text)
