import asyncio
import httpx
import random
import time
import psutil
import logging
import json
import platform
from fake_useragent import UserAgent
from typing import List, Dict, Optional, Tuple
from dataclasses import dataclass

@dataclass
class BrowserProfile:
    """ملف متصفح كامل لمحاكاة جهاز حقيقي"""
    user_agent: str
    viewport: Dict[str, int]
    device_type: str
    language: str
    timezone: str
    platform: str
    hardware_concurrency: int
    device_memory: int
    sec_ch_ua: str
    sec_ch_ua_mobile: str
    sec_ch_ua_platform: str

class AdvancedBrowserSimulator:
    """محاكي متصفح متقدم لمحاكاة الأجهزة الحقيقية"""
    
    def __init__(self):
        self.ua = UserAgent()
        
        # قواعد بيانات شاملة للأجهزة والمتصفحات
        self.device_profiles = {
            'desktop': [
                {
                    'viewport': {'width': 1920, 'height': 1080},
                    'platform': 'Windows NT 10.0; Win64; x64',
                    'memory': 8,
                    'concurrency': 8
                },
                {
                    'viewport': {'width': 1366, 'height': 768},
                    'platform': 'Windows NT 6.1; WOW64',
                    'memory': 4,
                    'concurrency': 4
                }
            ],
            'mobile': [
                {
                    'viewport': {'width': 390, 'height': 844},
                    'platform': 'iPhone; CPU iPhone OS 17_1_1 like Mac OS X',
                    'memory': 4,
                    'concurrency': 6
                },
                {
                    'viewport': {'width': 412, 'height': 915},
                    'platform': 'Linux; Android 14; SM-S911B',
                    'memory': 8,
                    'concurrency': 8
                }
            ]
        }
        
        self.languages = [
            'en-US,en;q=0.9',
            'ar-SA,ar;q=0.9,en;q=0.8',
            'fr-FR,fr;q=0.9,en;q=0.8',
            'de-DE,de;q=0.9,en;q=0.8'
        ]
        
        self.timezones = ['America/New_York', 'Europe/London', 'Asia/Dubai', 'Europe/Paris', 'Asia/Riyadh']

    def generate_browser_profile(self) -> BrowserProfile:
        """إنشاء ملف متصفح عشوائي متكامل"""
        device_type = 'mobile' if random.random() < 0.4 else 'desktop'
        device_profile = random.choice(self.device_profiles[device_type])
        
        # إنشاء رؤوس HTTP متوافقة مع المتصفحات الحديثة [citation:6]
        sec_ch_ua = self._generate_sec_ch_ua()
        
        return BrowserProfile(
            user_agent=self.ua.random,
            viewport=device_profile['viewport'],
            device_type=device_type,
            language=random.choice(self.languages),
            timezone=random.choice(self.timezones),
            platform=device_profile['platform'],
            hardware_concurrency=device_profile['concurrency'],
            device_memory=device_profile['memory'],
            sec_ch_ua=sec_ch_ua,
            sec_ch_ua_mobile='?1' if device_type == 'mobile' else '?0',
            sec_ch_ua_platform=self._get_platform_from_ua(device_profile['platform'])
        )

    def _generate_sec_ch_ua(self) -> str:
        """إنشاء رؤوس Sec-CH-UA لمحاكاة المتصفحات الحديثة"""
        chrome_versions = ['120.0.0.0', '121.0.0.0', '122.0.0.0', '119.0.0.0']
        return f'"Google Chrome";v="{random.choice(chrome_versions)}", "Chromium";v="{random.choice(chrome_versions)}", "Not?A_Brand";v="24"'

    def _get_platform_from_ua(self, platform_str: str) -> str:
        """استخراج النظام الأساسي من User-Agent"""
        if 'Windows' in platform_str:
            return '"Windows"'
        elif 'Mac' in platform_str:
            return '"macOS"'
        elif 'iPhone' in platform_str:
            return '"iOS"'
        elif 'Android' in platform_str:
            return '"Android"'
        else:
            return '"Linux"'

class IntelligentErrorHandler:
    """نظام ذكي للإصلاح التلقائي للأخطاء"""
    
    def __init__(self):
        self.error_patterns = {
            'connection': ['timeout', 'connection', 'network'],
            'rate_limit': ['429', 'too many', 'rate limit'],
            'server_error': ['500', '503', 'service unavailable'],
            'access_denied': ['403', 'forbidden'],
            'not_found': ['404', 'not found']
        }
        
        self.fix_strategies = {
            'connection': {'action': 'wait_retry', 'base_delay': 10, 'max_retries': 3},
            'rate_limit': {'action': 'long_wait', 'base_delay': 30, 'max_retries': 2},
            'server_error': {'action': 'wait_retry', 'base_delay': 15, 'max_retries': 3},
            'access_denied': {'action': 'change_identity', 'base_delay': 5, 'max_retries': 2},
            'not_found': {'action': 'skip', 'base_delay': 0, 'max_retries': 0}
        }

    def analyze_error(self, error_msg: str) -> Dict:
        """تحليل الخطأ وتحديد إستراتيجية الإصلاح"""
        error_lower = error_msg.lower()
        
        for error_type, patterns in self.error_patterns.items():
            for pattern in patterns:
                if pattern in error_lower:
                    strategy = self.fix_strategies[error_type].copy()
                    strategy['error_type'] = error_type
                    return strategy
        
        # إستراتيجية افتراضية للأخطاء غير المعروفة
        return {'action': 'wait_retry', 'base_delay': 8, 'max_retries': 2, 'error_type': 'unknown'}

class AdvancedVisitBot:
    """بوت الزيارات المتطور مع جميع الميزات"""
    
    def __init__(self):
        self.is_running = False
        self.browser_simulator = AdvancedBrowserSimulator()
        self.error_handler = IntelligentErrorHandler()
        
        # الإحصائيات المتقدمة
        self.stats = {
            'successful_visits': 0,
            'failed_visits': 0,
            'total_attempted': 0,
            'auto_fixed_errors': 0,
            'proxy_rotations': 0,
            'concurrent_tasks': 0,
            'errors_log': [],
            'performance_metrics': {
                'avg_response_time': 0,
                'success_rate': 0,
                'requests_per_second': 0
            }
        }
        
        self.target_url = ""
        self.desired_visits = 0
        self.current_session_id = None
        self.semaphore_value = 50
        self.semaphore = asyncio.Semaphore(self.semaphore_value)
        
        # إعدادات البروكسي السكني
        self.proxy_config = {
            'username': 'yahia_FwOsV',
            'password': 'Yahia+14118482',
            'entry_point': 'pr.oxylabs.io:7777'
        }
        
        self.countries = ['US', 'GB', 'CA', 'DE', 'FR', 'JP', 'SG', 'AU', 'NL', 'SE', 'AE', 'SA']
        
        # إعداد نظام التسجيل المتقدم
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(levelname)s - [%(name)s] %(message)s',
            handlers=[
                logging.FileHandler('bot_advanced.log', encoding='utf-8'),
                logging.StreamHandler()
            ]
        )
        self.logger = logging.getLogger(__name__)

    def generate_proxy_url(self, country: str = None) -> str:
        """إنشاء رابط بروكسي مع دولة عشوائية"""
        if country is None:
            country = random.choice(self.countries)
        
        return (f'http://customer-{self.proxy_config["username"]}-cc-{country}:'
                f'{self.proxy_config["password"]}@{self.proxy_config["entry_point"]}')

    async def execute_visit_with_retry(self, client: httpx.AsyncClient, url: str, visit_number: int) -> Tuple[bool, str]:
        """تنفيذ زيارة مع نظام إعادة المحاولة الذكي"""
        max_retries = 3
        retry_count = 0
        
        while retry_count < max_retries:
            try:
                # إنشاء هوية متصفح جديدة لكل محاولة
                browser_profile = self.browser_simulator.generate_browser_profile()
                
                # دوران البروكسي
                proxy_url = self.generate_proxy_url()
                self.stats['proxy_rotations'] += 1
                
                # إنشاء رؤوس HTTP متقدمة [citation:6]
                headers = self._create_advanced_headers(browser_profile)
                
                # إجراء الطلب مع توقيت
                start_time = time.time()
                response = await client.get(
                    url,
                    headers=headers,
                    proxies={"http://": proxy_url, "https://": proxy_url},
                    timeout=30.0,
                    follow_redirects=True
                )
                response_time = time.time() - start_time
                
                # محاكاة سلوك المستخدم البشري
                await self.simulate_human_behavior(browser_profile)
                
                if response.status_code == 200:
                    self._update_performance_metrics(response_time, True)
                    return True, f"نجاح - {response.status_code} - {response_time:.2f}s"
                else:
                    # معالجة أخطاء HTTP
                    error_msg = f"خطأ HTTP: {response.status_code}"
                    fix_result = await self.apply_intelligent_fix(error_msg, retry_count)
                    if fix_result and retry_count < max_retries - 1:
                        retry_count += 1
                        continue
                    else:
                        self._update_performance_metrics(response_time, False)
                        return False, error_msg
                        
            except Exception as e:
                error_msg = f"خطأ اتصال: {str(e)}"
                fix_result = await self.apply_intelligent_fix(error_msg, retry_count)
                if fix_result and retry_count < max_retries - 1:
                    retry_count += 1
                    continue
                else:
                    return False, error_msg
        
        return False, f"فشل بعد {max_retries} محاولات"

    def _create_advanced_headers(self, profile: BrowserProfile) -> Dict[str, str]:
        """إنشاء رؤوس HTTP متقدمة لمحاكاة المتصفح الحقيقي"""
        return {
            'User-Agent': profile.user_agent,
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,*/*;q=0.8',
            'Accept-Language': profile.language,
            'Accept-Encoding': 'gzip, deflate, br',
            'Cache-Control': 'no-cache',
            'Connection': 'keep-alive',
            'Upgrade-Insecure-Requests': '1',
            'Sec-Fetch-Dest': 'document',
            'Sec-Fetch-Mode': 'navigate',
            'Sec-Fetch-Site': 'none',
            'Sec-Fetch-User': '?1',
            'Sec-CH-UA': profile.sec_ch_ua,
            'Sec-CH-UA-Mobile': profile.sec_ch_ua_mobile,
            'Sec-CH-UA-Platform': profile.sec_ch_ua_platform,
            'Viewport-Width': str(profile.viewport['width']),
            'Device-Memory': str(profile.device_memory),
            'DNT': '1',
            'sec-ch-ua-full-version-list': profile.sec_ch_ua
        }

    async def simulate_human_behavior(self, profile: BrowserProfile):
        """محاكاة متقدمة لسلوك المستخدم البشري"""
        # وقت تحميل الصفحة عشوائي
        page_load_time = random.uniform(2, 8)
        await asyncio.sleep(page_load_time / 10)
        
        # محاكاة التمرير والنقر (للمتصفحات فقط)
        if profile.device_type == 'desktop':
            scroll_actions = random.randint(1, 4)
            for _ in range(scroll_actions):
                await asyncio.sleep(random.uniform(0.5, 2))
        
        # وقت قراءة الصفحة
        read_time = random.uniform(3, 12)
        await asyncio.sleep(read_time / 8)

    async def apply_intelligent_fix(self, error_msg: str, retry_count: int) -> bool:
        """تطبيق إصلاح ذكي بناءً على نوع الخطأ"""
        strategy = self.error_handler.analyze_error(error_msg)
        
        # تسجيل الخطأ
        self.stats['errors_log'].append({
            'timestamp': time.time(),
            'error': error_msg,
            'strategy': strategy,
            'retry_count': retry_count
        })
        
        if strategy['action'] == 'wait_retry':
            wait_time = strategy['base_delay'] * (retry_count + 1)
            await asyncio.sleep(wait_time)
            self.stats['auto_fixed_errors'] += 1
            return True
            
        elif strategy['action'] == 'long_wait':
            wait_time = strategy['base_delay'] * (retry_count + 1)
            await asyncio.sleep(wait_time)
            self.stats['auto_fixed_errors'] += 1
            return True
            
        elif strategy['action'] == 'change_identity':
            await asyncio.sleep(strategy['base_delay'])
            self.stats['auto_fixed_errors'] += 1
            return True
            
        elif strategy['action'] == 'skip':
            return False
        
        return False

    def _update_performance_metrics(self, response_time: float, success: bool):
        """تحديث مقاييس الأداء"""
        self.stats['performance_metrics']['avg_response_time'] = (
            self.stats['performance_metrics']['avg_response_time'] * 0.9 + response_time * 0.1
        )
        
        if success:
            total = self.stats['successful_visits'] + self.stats['failed_visits']
            if total > 0:
                self.stats['performance_metrics']['success_rate'] = (
                    self.stats['successful_visits'] / total * 100
                )

    def get_detailed_resources_usage(self) -> Dict:
        """الحصول على تقرير مفصل لاستهلاك الموارد"""
        try:
            process = psutil.Process()
            system_info = {
                'bot_memory_mb': round(process.memory_info().rss / 1024 / 1024, 2),
                'bot_cpu_percent': round(process.cpu_percent(interval=0.1), 2),
                'system_cpu_percent': round(psutil.cpu_percent(interval=0.1), 2),
                'system_memory_percent': round(psutil.virtual_memory().percent, 2),
                'active_threads': process.num_threads(),
                'network_connections': len(process.connections()),
                'semaphore_value': self.semaphore_value,
                'active_tasks': self.semaphore_value - self.semaphore._value if hasattr(self.semaphore, '_value') else 0,
                'system_platform': platform.system(),
                'python_version': platform.python_version()
            }
            return system_info
        except Exception as e:
            return {'error': f'لا يمكن قراءة الموارد: {str(e)}'}

    def get_intelligent_errors_report(self) -> str:
        """تقرير ذكي عن الأخطاء مع تحليلات"""
        if not self.stats['errors_log']:
            return "✅ لا توجد أخطاء مسجلة في النظام"
        
        # تحليل أنواع الأخطاء
        error_analysis = {}
        for error in self.stats['errors_log']:
            error_type = error['strategy']['error_type']
            error_analysis[error_type] = error_analysis.get(error_type, 0) + 1
        
        # إنشاء تقرير مفصل
        report = "📊 التقرير الذكي للأخطاء وتحليل الأداء\n"
        report += "=" * 60 + "\n\n"
        
        report += "📈 تحليل أنواع الأخطاء:\n"
        for error_type, count in error_analysis.items():
            percentage = (count / len(self.stats['errors_log'])) * 100
            report += f"   • {error_type}: {count} مرة ({percentage:.1f}%)\n"
        
        report += f"\n🔧 إحصائيات الإصلاح:\n"
        report += f"   • إجمالي الأخطاء: {len(self.stats['errors_log'])}\n"
        report += f"   • تم إصلاحها تلقائياً: {self.stats['auto_fixed_errors']}\n"
        report += f"   • نسبة الإصلاح: {(self.stats['auto_fixed_errors'] / len(self.stats['errors_log']) * 100) if self.stats['errors_log'] else 0:.1f}%\n"
        
        report += f"\n⚡ مقاييس الأداء:\n"
        report += f"   • متوسط وقت الاستجابة: {self.stats['performance_metrics']['avg_response_time']:.2f} ثانية\n"
        report += f"   • نسبة النجاح: {self.stats['performance_metrics']['success_rate']:.1f}%\n"
        
        # آخر 5 أخطاء
        report += f"\n🕒 آخر الأخطاء المسجلة:\n"
        for error in self.stats['errors_log'][-5:]:
            time_str = time.strftime('%H:%M:%S', time.localtime(error['timestamp']))
            report += f"   [{time_str}] {error['error']} (المحاولة: {error['retry_count'] + 1})\n"
        
        return report

    async def visit_task(self, client: httpx.AsyncClient, visit_number: int):
        """مهمة زيارة فردية مع التتبع المتقدم"""
        async with self.semaphore:
            self.stats['concurrent_tasks'] = self.semaphore_value - self.semaphore._value
            
            success, message = await self.execute_visit_with_retry(client, self.target_url, visit_number)
            
            if success:
                self.stats['successful_visits'] += 1
                if visit_number % 100 == 0:
                    self.logger.info(f"زيارة ناجحة #{visit_number}: {message}")
            else:
                self.stats['failed_visits'] += 1
                if visit_number % 50 == 0:
                    self.logger.warning(f"زيارة فاشلة #{visit_number}: {message}")
            
            self.stats['total_attempted'] += 1
            
            # تحديث الإحصائيات كل 500 زيارة
            if visit_number % 500 == 0:
                self.logger.info(f"تقدم الحملة: {visit_number}/{self.desired_visits}")

    async def run_advanced_campaign(self):
        """تشغيل حملة الزيارات المتقدمة"""
        self.logger.info("بدء الحملة المتقدمة للزيارات...")
        start_time = time.time()
        
        async with httpx.AsyncClient() as client:
            tasks = []
            for i in range(1, self.desired_visits + 1):
                if not self.is_running:
                    self.logger.info("تم إيقاف الحملة بواسطة المستخدم")
                    break
                
                task = asyncio.create_task(self.visit_task(client, i))
                tasks.append(task)
                
                # التحكم في معدل الإنشاء
                if i % 25 == 0:
                    await asyncio.sleep(0.05)
            
            # انتظار انتهاء جميع المهام
            results = await asyncio.gather(*tasks, return_exceptions=True)
            
            # تحليل النتائج
            successful_tasks = sum(1 for r in results if not isinstance(r, Exception) and r)
            self.logger.info(f"اكتملت الحملة: {successful_tasks}/{len(tasks)} مهام ناجحة")
        
        total_time = time.time() - start_time
        self.logger.info(f"الوقت الإجمالي: {total_time:.2f} ثانية")
        self.logger.info(f"معدل الزيارات: {self.stats['total_attempted'] / total_time if total_time > 0 else 0:.2f} زيارة/ثانية")

    # ... (الأوامر والواجهة من الكود السابق مع جميع الميزات)

    def set_semaphore(self, new_value: int):
        """تعديل عدد العمليات المتوازية"""
        if new_value <= 0:
            return "❌ يجب أن يكون الرقم أكبر من الصفر"
        
        self.semaphore_value = new_value
        self.semaphore = asyncio.Semaphore(new_value)
        return f"✅ تم تعديل عدد العمليات المتوازية إلى: {new_value}"

    def show_comprehensive_stats(self):
        """عرض إحصائيات شاملة"""
        success_rate = (self.stats['successful_visits'] / self.stats['total_attempted'] * 100) if self.stats['total_attempted'] > 0 else 0
        progress = (self.stats['total_attempted'] / self.desired_visits * 100) if self.desired_visits > 0 else 0
        
        stats_text = f"""
📊 الإحصائيات الشاملة للبوت المتطور:

🎯 التقدم: {progress:.1f}% ({self.stats['total_attempted']:,}/{self.desired_visits:,})
✅ النجاح: {self.stats['successful_visits']:,} 
❌ الفشل: {self.stats['failed_visits']:,}
📈 معدل النجاح: {success_rate:.1f}%

🔧 النظام المتقدم:
   🔄 الأخطاء المصلحة: {self.stats['auto_fixed_visits']:,}
   🌍 دورات البروكسي: {self.stats['proxy_rotations']:,}
   ⚡ العمليات النشطة: {self.stats['concurrent_tasks']}
   🕒 متوسط الاستجابة: {self.stats['performance_metrics']['avg_response_time']:.2f} ثانية

💾 استهلاك الموارد:
"""
        resources = self.get_detailed_resources_usage()
        if 'error' not in resources:
            stats_text += f"""
   🧠 ذاكرة البوت: {resources['bot_memory_mb']} MB
   ⚙️ معالج البوت: {resources['bot_cpu_percent']}%
   🔄 معالج النظام: {resources['system_cpu_percent']}%
   💾 ذاكرة النظام: {resources['system_memory_percent']}%
   🧵 الخيوط النشطة: {resources['active_threads']}
"""
        return stats_text

# واجهة الأوامر الرئيسية المحدثة
async def main():
    bot = AdvancedVisitBot()
    
    print("=" * 70)
    print("🚀 بوت الزيارات المتطور - الإصدار الذكي المتكامل")
    print("=" * 70)
    print("أدخل 'help' لرؤية جميع الأوامر المتاحة")
    
    while True:
        try:
            command = input("\n🎯 أدخل الأمر: ").strip().split()
            
            if not command:
                continue
                
            cmd = command[0].lower()
            
            if cmd == 'exit':
                bot.stop_bot()
                print("👋 إلى اللقاء!")
                break
            elif cmd == 'help':
                print(bot.show_help())
            elif cmd == 'start':
                # ... (كود البدء)
            elif cmd == 'resources':
                usage = bot.get_detailed_resources_usage()
                print(json.dumps(usage, indent=2, ensure_ascii=False))
            elif cmd == 'errors':
                print(bot.get_intelligent_errors_report())
            elif cmd == 'stats':
                print(bot.show_comprehensive_stats())
            # ... (بقية الأوامر)
                
        except KeyboardInterrupt:
            print("\n\n🛑 تم إيقاف البرنامج.")
            bot.stop_bot()
            break

if __name__ == "__main__":
    asyncio.run(main())
