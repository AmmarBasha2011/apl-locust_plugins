Last updated: 2026-12-05

# مكتبة locust_plugins للغة APL

مكتبة locust_plugins للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `locust_plugins`.

## التثبيت

```
عمار مكتبة تحميل locust_plugins
```

أو من داخل مشروعك:

```apl
استورد locust_plugins
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `locust_plugins`، فلازم تكون متسطبة:

```
pip install locust-plugins
```

## الكلمات اللي بتضيفها

**115 عنصراً عربياً** (الدوال: 110، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `لوكوست_بلوجينس_أضف_ارجومينتس` | `locust_plugins.add_arguments` | دالة |
| `لوكوست_بلوجينس_انتظار_وقت_كونستانت_إجمالي_باسينج` | `locust_plugins.wait_time.constant_total_pacing` | دالة |
| `لوكوست_بلوجينس_انتظار_وقت_كونستانت_إجمالي_يبس` | `locust_plugins.wait_time.constant_total_ips` | دالة |
| `لوكوست_بلوجينس_انتظار_وقت_كويتينج` | `locust_plugins.wait_time.quitting` | دالة |
| `لوكوست_بلوجينس_ترانساكتيون_ماناجير_ترانساكتيون_ماناجير` | `locust_plugins.transaction_manager.TransactionManager` | دالة |
| `لوكوست_بلوجينس_ترانساكتيون_ماناجير_ترانساكتيون_ماناجير_بدء_ترانساكتيون` | `locust_plugins.transaction_manager.TransactionManager.start_transaction` | دالة |
| `لوكوست_بلوجينس_ترانساكتيون_ماناجير_ترانساكتيون_ماناجير_عند_لوكوست_ينيت` | `locust_plugins.transaction_manager.TransactionManager.on_locust_init` | دالة |
| `لوكوست_بلوجينس_ترانساكتيون_ماناجير_ترانساكتيون_ماناجير_نهاية_ترانساكتيون` | `locust_plugins.transaction_manager.TransactionManager.end_transaction` | دالة |
| `لوكوست_بلوجينس_دو_تشيكس` | `locust_plugins.do_checks` | دالة |
| `لوكوست_بلوجينس_ديستريبوتور_ديستريبوتور` | `locust_plugins.distributor.Distributor` | دالة |
| `لوكوست_بلوجينس_ضبط_وب_ليميتس` | `locust_plugins.set_up_limits` | دالة |
| `لوكوست_بلوجينس_عند_لوكوست_ينيت` | `locust_plugins.on_locust_init` | دالة |
| `لوكوست_بلوجينس_كسفريدير_CSV_ريدير` | `locust_plugins.csvreader.CSVReader` | دالة |
| `لوكوست_بلوجينس_كسفريدير_CSV_قاموس_ريدير` | `locust_plugins.csvreader.CSVDictReader` | دالة |
| `لوكوست_بلوجينس_كونيكتيون_بولس_ريكويست_بول` | `locust_plugins.connection_pools.RequestPool` | دالة |
| `لوكوست_بلوجينس_كونيكتيون_بولس_ريكويست_بول_احذف` | `locust_plugins.connection_pools.RequestPool.delete` | دالة |
| `لوكوست_بلوجينس_كونيكتيون_بولس_ريكويست_بول_باتش` | `locust_plugins.connection_pools.RequestPool.patch` | دالة |
| `لوكوست_بلوجينس_كونيكتيون_بولس_ريكويست_بول_بوت` | `locust_plugins.connection_pools.RequestPool.put` | دالة |
| `لوكوست_بلوجينس_كونيكتيون_بولس_ريكويست_بول_بوست` | `locust_plugins.connection_pools.RequestPool.post` | دالة |
| `لوكوست_بلوجينس_كونيكتيون_بولس_ريكويست_بول_جلب` | `locust_plugins.connection_pools.RequestPool.get` | دالة |
| `لوكوست_بلوجينس_كونيكتيون_بولس_ريكويست_بول_خيارات` | `locust_plugins.connection_pools.RequestPool.options` | دالة |
| `لوكوست_بلوجينس_كونيكتيون_بولس_ريكويست_بول_رأس` | `locust_plugins.connection_pools.RequestPool.head` | دالة |
| `لوكوست_بلوجينس_كونيكتيون_بولس_ريكويست_بول_رينام_ريكويست` | `locust_plugins.connection_pools.RequestPool.rename_request` | دالة |
| `لوكوست_بلوجينس_كونيكتيون_بولس_فاست_هتب_بول` | `locust_plugins.connection_pools.FastHttpPool` | دالة |
| `لوكوست_بلوجينس_كونيكتيون_بولس_فاست_هتب_بول_احذف` | `locust_plugins.connection_pools.FastHttpPool.delete` | دالة |
| `لوكوست_بلوجينس_كونيكتيون_بولس_فاست_هتب_بول_باتش` | `locust_plugins.connection_pools.FastHttpPool.patch` | دالة |
| `لوكوست_بلوجينس_كونيكتيون_بولس_فاست_هتب_بول_بوت` | `locust_plugins.connection_pools.FastHttpPool.put` | دالة |
| `لوكوست_بلوجينس_كونيكتيون_بولس_فاست_هتب_بول_بوست` | `locust_plugins.connection_pools.FastHttpPool.post` | دالة |
| `لوكوست_بلوجينس_كونيكتيون_بولس_فاست_هتب_بول_جلب` | `locust_plugins.connection_pools.FastHttpPool.get` | دالة |
| `لوكوست_بلوجينس_كونيكتيون_بولس_فاست_هتب_بول_خيارات` | `locust_plugins.connection_pools.FastHttpPool.options` | دالة |
| `لوكوست_بلوجينس_كونيكتيون_بولس_فاست_هتب_بول_رأس` | `locust_plugins.connection_pools.FastHttpPool.head` | دالة |
| `لوكوست_بلوجينس_كونيكتيون_بولس_فاست_هتب_بول_رينام_ريكويست` | `locust_plugins.connection_pools.FastHttpPool.rename_request` | دالة |
| `لوكوست_بلوجينس_كونيكتيون_بولس_فورك_جديد_ريكويست_وبج` | `locust_plugins.connection_pools.ForceNewRequestObj` | دالة |
| `لوكوست_بلوجينس_كونيكتيون_بولس_فورك_جديد_ريكويست_وبج_احذف` | `locust_plugins.connection_pools.ForceNewRequestObj.delete` | دالة |
| `لوكوست_بلوجينس_كونيكتيون_بولس_فورك_جديد_ريكويست_وبج_باتش` | `locust_plugins.connection_pools.ForceNewRequestObj.patch` | دالة |
| `لوكوست_بلوجينس_كونيكتيون_بولس_فورك_جديد_ريكويست_وبج_بوت` | `locust_plugins.connection_pools.ForceNewRequestObj.put` | دالة |
| `لوكوست_بلوجينس_كونيكتيون_بولس_فورك_جديد_ريكويست_وبج_بوست` | `locust_plugins.connection_pools.ForceNewRequestObj.post` | دالة |
| `لوكوست_بلوجينس_كونيكتيون_بولس_فورك_جديد_ريكويست_وبج_جلب` | `locust_plugins.connection_pools.ForceNewRequestObj.get` | دالة |
| `لوكوست_بلوجينس_كونيكتيون_بولس_فورك_جديد_ريكويست_وبج_خيارات` | `locust_plugins.connection_pools.ForceNewRequestObj.options` | دالة |
| `لوكوست_بلوجينس_كونيكتيون_بولس_فورك_جديد_ريكويست_وبج_رأس` | `locust_plugins.connection_pools.ForceNewRequestObj.head` | دالة |
| `لوكوست_بلوجينس_كونيكتيون_بولس_فورك_جديد_ريكويست_وبج_رينام_ريكويست` | `locust_plugins.connection_pools.ForceNewRequestObj.rename_request` | دالة |
| `لوكوست_بلوجينس_كونيكتيون_بولس_فورك_جديد_فاست_HTTP_وبج` | `locust_plugins.connection_pools.ForceNewFastHTTPObj` | دالة |
| `لوكوست_بلوجينس_كونيكتيون_بولس_فورك_جديد_فاست_HTTP_وبج_احذف` | `locust_plugins.connection_pools.ForceNewFastHTTPObj.delete` | دالة |
| `لوكوست_بلوجينس_كونيكتيون_بولس_فورك_جديد_فاست_HTTP_وبج_باتش` | `locust_plugins.connection_pools.ForceNewFastHTTPObj.patch` | دالة |
| `لوكوست_بلوجينس_كونيكتيون_بولس_فورك_جديد_فاست_HTTP_وبج_بوت` | `locust_plugins.connection_pools.ForceNewFastHTTPObj.put` | دالة |
| `لوكوست_بلوجينس_كونيكتيون_بولس_فورك_جديد_فاست_HTTP_وبج_بوست` | `locust_plugins.connection_pools.ForceNewFastHTTPObj.post` | دالة |
| `لوكوست_بلوجينس_كونيكتيون_بولس_فورك_جديد_فاست_HTTP_وبج_جلب` | `locust_plugins.connection_pools.ForceNewFastHTTPObj.get` | دالة |
| `لوكوست_بلوجينس_كونيكتيون_بولس_فورك_جديد_فاست_HTTP_وبج_خيارات` | `locust_plugins.connection_pools.ForceNewFastHTTPObj.options` | دالة |
| `لوكوست_بلوجينس_كونيكتيون_بولس_فورك_جديد_فاست_HTTP_وبج_رأس` | `locust_plugins.connection_pools.ForceNewFastHTTPObj.head` | دالة |
| `لوكوست_بلوجينس_كونيكتيون_بولس_فورك_جديد_فاست_HTTP_وبج_رينام_ريكويست` | `locust_plugins.connection_pools.ForceNewFastHTTPObj.rename_request` | دالة |
| `لوكوست_بلوجينس_ليستينيرس_إيقاف_وسير_عند_فيل` | `locust_plugins.listeners.StopUserOnFail` | دالة |
| `لوكوست_بلوجينس_ليستينيرس_إيقاف_وسير_عند_فيل_ريكويست` | `locust_plugins.listeners.StopUserOnFail.request` | دالة |
| `لوكوست_بلوجينس_ليستينيرس_جميتير_جميتير_ليستينير` | `locust_plugins.listeners.jmeter.JmeterListener` | دالة |
| `لوكوست_بلوجينس_ليستينيرس_جميتير_جميتير_ليستينير_أضف_نتيجة` | `locust_plugins.listeners.jmeter.JmeterListener.add_result` | دالة |
| `لوكوست_بلوجينس_ليستينيرس_ريستشيدول_تاسك_عند_فيل` | `locust_plugins.listeners.RescheduleTaskOnFail` | دالة |
| `لوكوست_بلوجينس_ليستينيرس_ريستشيدول_تاسك_عند_فيل_ريكويست` | `locust_plugins.listeners.RescheduleTaskOnFail.request` | دالة |
| `لوكوست_بلوجينس_ليستينيرس_شغّل_عند_فيل` | `locust_plugins.listeners.RunOnFail` | دالة |
| `لوكوست_بلوجينس_ليستينيرس_شغّل_عند_فيل_ريكويست` | `locust_plugins.listeners.RunOnFail.request` | دالة |
| `لوكوست_بلوجينس_ليستينيرس_شغّل_عند_وسير_خطأ` | `locust_plugins.listeners.RunOnUserError` | دالة |
| `لوكوست_بلوجينس_ليستينيرس_شغّل_عند_وسير_خطأ_وسير_خطأ` | `locust_plugins.listeners.RunOnUserError.user_error` | دالة |
| `لوكوست_بلوجينس_ليستينيرس_كلاودواتش_ريكويست_نتيجة` | `locust_plugins.listeners.cloudwatch.RequestResult` | دالة |
| `لوكوست_بلوجينس_ليستينيرس_كلاودواتش_ريكويست_نتيجة_ابي_يد` | `locust_plugins.listeners.cloudwatch.RequestResult.api_id` | دالة |
| `لوكوست_بلوجينس_ليستينيرس_كلاودواتش_ريكويست_نتيجة_جلب_كل_ميتريكس` | `locust_plugins.listeners.cloudwatch.RequestResult.get_all_metrics` | دالة |
| `لوكوست_بلوجينس_ليستينيرس_كلاودواتش_ريكويست_نتيجة_جلب_كو_ميتريكس_ريسبونس_حجم_ريكورد` | `locust_plugins.listeners.cloudwatch.RequestResult.get_cw_metrics_response_size_record` | دالة |
| `لوكوست_بلوجينس_ليستينيرس_كلاودواتش_ريكويست_نتيجة_جلب_كو_ميتريكس_ريسبونس_وقت_ريكورد` | `locust_plugins.listeners.cloudwatch.RequestResult.get_cw_metrics_response_time_record` | دالة |
| `لوكوست_بلوجينس_ليستينيرس_كلاودواتش_ريكويست_نتيجة_جلب_كو_ميتريكس_عدد_ريكورد` | `locust_plugins.listeners.cloudwatch.RequestResult.get_cw_metrics_count_record` | دالة |
| `لوكوست_بلوجينس_ليستينيرس_كلاودواتش_ريكويست_نتيجة_جلب_كو_ميتريكس_فيلور_عدد_ريكورد` | `locust_plugins.listeners.cloudwatch.RequestResult.get_cw_metrics_failure_count_record` | دالة |
| `لوكوست_بلوجينس_ليستينيرس_كلاودواتش_ريكويست_نتيجة_جلب_متري_ديمينسيونس` | `locust_plugins.listeners.cloudwatch.RequestResult.get_metric_dimensions` | دالة |
| `لوكوست_بلوجينس_ليستينيرس_كلاودواتش_كلاودواتش_ادابتير` | `locust_plugins.listeners.cloudwatch.CloudwatchAdapter` | دالة |
| `لوكوست_بلوجينس_ليستينيرس_كلاودواتش_كلاودواتش_ادابتير_عند_تيست_إيقاف` | `locust_plugins.listeners.cloudwatch.CloudwatchAdapter.on_test_stop` | دالة |
| `لوكوست_بلوجينس_ليستينيرس_كلاودواتش_كلاودواتش_ادابتير_عند_تيست_بدء` | `locust_plugins.listeners.cloudwatch.CloudwatchAdapter.on_test_start` | دالة |
| `لوكوست_بلوجينس_ليستينيرس_كلاودواتش_كلاودواتش_ادابتير_عند_ريكويست` | `locust_plugins.listeners.cloudwatch.CloudwatchAdapter.on_request` | دالة |
| `لوكوست_بلوجينس_ليستينيرس_كلاودواتش_كلاودواتش_ادابتير_ميتريكس_ناميسباك` | `locust_plugins.listeners.cloudwatch.CloudwatchAdapter.metrics_namespace` | دالة |
| `لوكوست_بلوجينس_ليستينيرس_كويت_عند_فيل` | `locust_plugins.listeners.QuitOnFail` | دالة |
| `لوكوست_بلوجينس_ليستينيرس_كويت_عند_فيل_ريكويست` | `locust_plugins.listeners.QuitOnFail.request` | دالة |
| `لوكوست_بلوجينس_ليستينيرس_يكسيت_عند_فيل` | `locust_plugins.listeners.ExitOnFail` | دالة |
| `لوكوست_بلوجينس_ليستينيرس_يكسيت_عند_فيل_ريكويست` | `locust_plugins.listeners.ExitOnFail.request` | دالة |
| `لوكوست_بلوجينس_ليستينيرس_ينتيروبت_تاسك_عند_فيل` | `locust_plugins.listeners.InterruptTaskOnFail` | دالة |
| `لوكوست_بلوجينس_ليستينيرس_ينتيروبت_تاسك_عند_فيل_ريكويست` | `locust_plugins.listeners.InterruptTaskOnFail.request` | دالة |
| `لوكوست_بلوجينس_مونجوريدير_مجرد_ريدير` | `locust_plugins.mongoreader.AbstractReader` | دالة |
| `لوكوست_بلوجينس_مونجوريدير_مجرد_ريدير_وسير` | `locust_plugins.mongoreader.AbstractReader.user` | دالة |
| `لوكوست_بلوجينس_مونجوريدير_مونجو_LRU_ريدير` | `locust_plugins.mongoreader.MongoLRUReader` | دالة |
| `لوكوست_بلوجينس_مونجوريدير_مونجو_ريدير` | `locust_plugins.mongoreader.MongoReader` | دالة |
| `لوكوست_بلوجينس_مونجوريدير_مونجو_ريدير_وسير` | `locust_plugins.mongoreader.MongoReader.user` | دالة |
| `لوكوست_بلوجينس_مونجوريدير_نو_وسير_استثناء` | `locust_plugins.mongoreader.NoUserException` | دالة |
| `لوكوست_بلوجينس_مونجوريدير_وسير` | `locust_plugins.mongoreader.User` | دالة |
| `لوكوست_بلوجينس_ميسينج_يكسترا` | `locust_plugins.missing_extra` | دالة |
| `لوكوست_بلوجينس_وتيلس_برينت_جسون_عند_ديكود_فيل` | `locust_plugins.utils.print_json_on_decode_fail` | دالة |
| `لوكوست_بلوجينس_وسيرس_ريساورك_فاست_هتب_وسير_ويث_ريساورسيس` | `locust_plugins.users.resource.FastHttpUserWithResources` | دالة |
| `لوكوست_بلوجينس_وسيرس_ريساورك_هتب_وسير_ويث_ريساورسيس` | `locust_plugins.users.resource.HttpUserWithResources` | دالة |
| `لوكوست_بلوجينس_وسيرس_ريساورك_يمبيديد_ريساورك_ماناجير` | `locust_plugins.users.resource.EmbeddedResourceManager` | دالة |
| `لوكوست_بلوجينس_وسيرس_ريساورك_يمبيديد_ريساورك_ماناجير_جلب_يمبيديد_ريساورسيس` | `locust_plugins.users.resource.EmbeddedResourceManager.get_embedded_resources` | دالة |
| `لوكوست_بلوجينس_وسيرس_فتب_فتب_كلينت` | `locust_plugins.users.ftp.FtpClient` | دالة |
| `لوكوست_بلوجينس_وسيرس_فتب_فتب_كلينت_احذف_ملف` | `locust_plugins.users.ftp.FtpClient.delete_file` | دالة |
| `لوكوست_بلوجينس_وسيرس_فتب_فتب_كلينت_تشانج_وركينج_دير` | `locust_plugins.users.ftp.FtpClient.change_working_dir` | دالة |
| `لوكوست_بلوجينس_وسيرس_فتب_فتب_كلينت_دونلود_ملف` | `locust_plugins.users.ftp.FtpClient.download_file` | دالة |
| `لوكوست_بلوجينس_وسيرس_فتب_فتب_كلينت_ديسكونيكت` | `locust_plugins.users.ftp.FtpClient.disconnect` | دالة |
| `لوكوست_بلوجينس_وسيرس_فتب_فتب_كلينت_كونيكت` | `locust_plugins.users.ftp.FtpClient.connect` | دالة |
| `لوكوست_بلوجينس_وسيرس_فتب_فتب_كلينت_وبلود_ملف` | `locust_plugins.users.ftp.FtpClient.upload_file` | دالة |
| `لوكوست_بلوجينس_وسيرس_فتب_فتب_وسير` | `locust_plugins.users.ftp.FtpUser` | دالة |
| `لوكوست_بلوجينس_وسيرس_ويبدريفير_ويب_دريفير_ريسبونس_كونتيكست_ماناجير` | `locust_plugins.users.webdriver.WebDriverResponseContextManager` | دالة |
| `لوكوست_بلوجينس_وسيرس_ويبدريفير_ويب_دريفير_ريسبونس_كونتيكست_ماناجير_سوكسيس` | `locust_plugins.users.webdriver.WebDriverResponseContextManager.success` | دالة |
| `لوكوست_بلوجينس_وسيرس_ويبدريفير_ويب_دريفير_ريسبونس_كونتيكست_ماناجير_فيلور` | `locust_plugins.users.webdriver.WebDriverResponseContextManager.failure` | دالة |
| `لوكوست_بلوجينس_وسيرس_ويبدريفير_ويبدريفير_كلينت` | `locust_plugins.users.webdriver.WebdriverClient` | دالة |
| `لوكوست_بلوجينس_وسيرس_ويبدريفير_ويبدريفير_كلينت_لوكوست_جد_يليمينت` | `locust_plugins.users.webdriver.WebdriverClient.locust_find_element` | دالة |
| `لوكوست_بلوجينس_وسيرس_ويبدريفير_ويبدريفير_وسير` | `locust_plugins.users.webdriver.WebdriverUser` | دالة |
| `لوكوست_بلوجينس_وسيرس_ويبدريفير_ويبدريفير_وسير_امسح` | `locust_plugins.users.webdriver.WebdriverUser.clear` | دالة |
| `لوكوست_بلوجينس_وسيرس_ويبدريفير_ويبدريفير_وسير_امسح_كوكيس` | `locust_plugins.users.webdriver.WebdriverUser.clear_cookies` | دالة |
| `لوكوست_بلوجينس_وسيرس_ويبدريفير_ويبدريفير_وسير_ريكويست` | `locust_plugins.users.webdriver.WebdriverUser.request` | دالة |
| `لوكوست_بلوجينس_وسيرس_ويبدريفير_ويبدريفير_وسير_عند_إيقاف` | `locust_plugins.users.webdriver.WebdriverUser.on_stop` | دالة |
| `لوكوست_بلوجينس_انتظار_وقت_IPS_نافذة_SIZE` | `locust_plugins.wait_time.IPS_WINDOW_SIZE` | ثابت |
| `لوكوست_بلوجينس_ليستينيرس_كلاودواتش_ريكويست_نتيجة_ستاتوس_سوكسيس` | `locust_plugins.listeners.cloudwatch.RequestResult.STATUS_SUCCESS` | ثابت |
| `لوكوست_بلوجينس_ليستينيرس_كلاودواتش_ريكويست_نتيجة_ستاتوس_فيلور` | `locust_plugins.listeners.cloudwatch.RequestResult.STATUS_FAILURE` | ثابت |
| `لوكوست_بلوجينس_ليستينيرس_كلاودواتش_كلاودواتش_ادابتير_ريكويستس_BATCH_SIZE` | `locust_plugins.listeners.cloudwatch.CloudwatchAdapter.REQUESTS_BATCH_SIZE` | ثابت |
| `لوكوست_بلوجينس_ليستينيرس_كلاودواتش_كلاودواتش_ادابتير_كلاودواتش_ميتريكس_BATCH_SIZE` | `locust_plugins.listeners.cloudwatch.CloudwatchAdapter.CLOUDWATCH_METRICS_BATCH_SIZE` | ثابت |
