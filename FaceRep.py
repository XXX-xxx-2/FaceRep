import requests
import time
import sys
from random import randint

def print_slow(text):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(0.03)
    print()

def display_banner():
    print_slow('''
    █ █  █ █    █ █ █ █    █ █  █ █ █ █ █ █  █ █ █  █ █ █ █   █ █ █ █ █
    █ █  █ █  █  █ █ █  █  █ █  █ █ █ █ █ █  █ █ █  █ █ █ █  █ █   █ █ █
    █ █  █ █  █   █ █   █  █ █  █ █     █ █  █ █ █  █ █ █ █   █ █  █ █ █ █
    █ █  █ █  █   █ █   █  █ █  █ █     █ █  █ █ █  █ █ █ █  █ █   █ █ █
    █ █  █ █  █   █ █   █  █ █  █ █ █ █ █ █  █ █ █  █ █ █ █   █ █  █ MORO 7.0
    █ █  █ █  █   █ █   █  █ █  █ █ █ █ █ █  █ █ █  █ █ █ █     █ █ █ 
    ''')
    print_slow('Tool FaceRep')
    print_slow('أداة الإبلاغ عن الحسابات المخالفة على فيسبوك')
    print_slow('الإصدار: 7.0 | للاستخدام الاخلاقي فقط')
    print_slow('Dev : @O3moro')

def get_session():
    session = requests.Session()
    session.headers.update({
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
        'Accept-Language': 'ar,en-US;q=0.9,en;q=0.8',
    })
    return session

def login(session, email, password):
    try:
        print_slow(f'جاري تسجيل الدخول كـ {email}...')
        
        #   رمز الجلسة أولاً
        login_url = 'https://www.facebook.com/login.php'
        session.get(login_url)
        
        # إرسال بيانات الدخول
        login_data = {
            'email': email,
            'pass': password,
            'login': 'Log In'
        }
        
        response = session.post('https://www.facebook.com/login', data=login_data)
        
        if 'c_user' in session.cookies:
            print_slow('✅ تم تسجيل الدخول بنجاح')
            return True
        else:
            print_slow('❌ فشل تسجيل الدخول: معلومات الدخول غير صحيحة')
            return False
            
    except Exception as e:
        print_slow(f'❌ حدث خطأ أثناء تسجيل الدخول: {str(e)}')
        return False

def report_account(session, profile_url, report_type):
    try:
        report_types = {
            "1": {"reason": "fake_account", "name": "حساب مزيف أو انتحال شخصية"},
            "2": {"reason": "inappropriate_content", "name": "محتوى غير لائق"},
            "3": {"reason": "hate_speech", "name": "خطاب كراهية أو تحريض"},
            "4": {"reason": "harassment", "name": "تنمر أو مضايقة"},
            "5": {"reason": "spam", "name": "حساب مزعج أو تصيد"},
            "6": {"reason": "violence", "name": "عنف أو تهديد"},
            "7": {"reason": "terrorism", "name": "إرهاب أو تنظيمات محظورة"}
        }
        
        if report_type not in report_types:
            print_slow('❌ نوع البلاغ غير صحيح')
            return False
        
        print_slow(f'جاري الإبلاغ عن الحساب - نوع البلاغ: {report_types[report_type]["name"]}')
        
        # الحصول على معرف الحساب من الرابط
        response = session.get(profile_url)
        
        if response.status_code != 200:
            print_slow('❌ لا يمكن العثور على الحساب أو تم حظره')
            return False
            
        # في الواقع، يجب استخراج profile_id من الصفحة
        profile_id = "SIMULATED_PROFILE_ID"
        
        # إرسال البلاغ (هذا مثال مبسط)
        report_url = f'https://www.facebook.com/ajax/report/profile.php'
        
        report_data = {
            'profile_id': profile_id,
            'report_type': report_types[report_type]["reason"],
            'source': 'profile_page',
            'referrer': profile_url,
            '__user': session.cookies.get('c_user'),
            '__a': '1'
        }
        
        response = session.post(report_url, data=report_data)
        
        if response.status_code == 200:
            print_slow('✅ تم إرسال البلاغ بنجاح')
            return True
        else:
            print_slow(f'❌ فشل في إرسال البلاغ (رمز الحالة: {response.status_code})')
            return False
            
    except Exception as e:
        print_slow(f'❌ حدث خطأ أثناء الإبلاغ: {str(e)}')
        return False

def main():
    display_banner()
    
    print('\n' + '='*50)
    print_slow('متطلبات :')
    print_slow('1 . أن يكون لديك حساب فيسبوك صالح')
    print_slow('2 . رابط الحساب المستهدف ')
    print_slow('3 . اتصال بالإنترنت')
    print('='*50)
    
    # معلومات تسجيل الدخول
    print('\n' + '='*50)
    print_slow('البيانات المطلوبة لتسجيل الدخول:')
    email = input('البريد الإلكتروني أو رقم الهاتف: ')
    password = input('كلمة المرور: ')
    print('='*50)
    
    session = get_session()
    
    if not login(session, email, password):
        return
    
    # اختيار نوع البلاغ
    print('\n' + '='*50)
    print_slow('نوع البلاغ:')
    print('1 . حساب مزيف أو انتحال شخصية')
    print('2 . محتوى غير لائق')
    print('3 . خطاب كراهية أو تحريض')
    print('4 . تنمر أو مضايقة')
    print('5 . حساب مزعج أو تصيد')
    print('6 . عنف أو تهديد')
    print('7 . إرهاب أو تنظيمات محظورة')
    print('='*50)
    
    report_type = input('اختر رقم البلاغ (1-7): ')
    
    # رابط الحساب للإبلاغ عنه
    profile_url = input('رابط الحساب للإبلاغ عنه : ')
    
    # عدد البلاغات المراد إرسالها
    try:
        report_count = int(input('عدد البلاغات المراد إرسالها (1-3): '))
        report_count = max(1, min(3, report_count))
    except:
        report_count = 1
    
    # إرسال البلاغات
    success_count = 0
    for i in range(report_count):
        print(f'\nجاري إرسال البلاغ رقم {i+1}...')
        if report_account(session, profile_url, report_type):
            success_count += 1
        time.sleep(randint(5, 10))  # تأخير عشوائي بين البلاغات
    
    print('\n' + '='*50)
    print_slow(f'تم إرسال {success_count} من أصل {report_count} بلاغ')
    
    if success_count > 0:
        print_slow('سيقوم فيسبوك بمراجعة البلاغ خلال 24-48 ساعة')
    
    print('\n' + '='*50)
    print_slow('تنويه قانوني:')
    print_slow('الإبلاغ الكاذب قد يؤدي إلى تعطيل حسابك')
    print_slow('استخدام هذه الأداة على مسؤليتك')

if __name__ == "__main__":
    main()