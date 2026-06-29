# Silver-hand 🛡️

**Silver-hand** هو منصة شاملة لاختبار الاختراق الأخلاقي (Ethical Penetration Testing) مكتوبة بلغة Python. تم تصميم الأداة للمساعدة في تقييم الأمان المصرح به والاختبار الأخلاقي.

## ⚠️ إخلاء مسؤولية أخلاقي

**هذه الأداة مخصصة للاستخدام الأخلاقي فقط!**

- استخدم هذه الأداة فقط على الأنظمة التي تمتلكها أو لديك إذن كتابي صريح باختبارها
- أي استخدام غير قانوني أو غير مصرح به يقع تحت مسؤوليتك الكاملة
- المطور غير مسؤول عن أي استخدام غير أخلاقي أو غير قانوني للأداة

## 🚀 المميزات

### الوحدات الأساسية
- **فحص الشبكة** - اكتشاف الأجهزة المتصلة
- **فحص المنافذ** - اكتشاف المنافذ المفتوحة
- **كشف الخدمات** - تحديد الخدمات والإصدارات
- **استخراج النطاقات الفرعية** - اكتشاف النطاقات الفرعية
- **جمع معلومات DNS** - استخراج سجلات DNS

### الفحص المتقدم
- **فحص تطبيقات الويب** - اكتشاف ثغرات الويب
- **فحص SSL/TLS** - تحليل الشهادات والتكوينات
- **استخراج البيانات الوصفية** - جمع معلومات الهدف

### المميزات المتقدمة
- **الفحص العميق للروابط** - اكتشاف نقاط الضعف التفصيلية
- **صائد الثغرات الصفرية** - البحث عن الثغرات المحتملة
- **محرك إثبات المفهوم** - إنشاء واختبار PoC بشكل آمن

## 📋 المتطلبات

### متطلبات النظام
- Python 3.8 أو أحدث
- نظام تشغيل: Windows/Linux/macOS
- اتصال إنترنت (للبعض من الميزات)

### التبعيات الأساسية
```bash
pip install -r requirements.txt
```

## 🛠️ التثبيت

### 1. استنساخ المستودع
```bash
git clone https://github.com/SayerLinux/silver-hand.git
cd silver-hand
```

### 2. إنشاء بيئة افتراضية (موصى به)
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/macOS
source venv/bin/activate
```

### 3. تثبيت المتطلبات
```bash
pip install -r requirements.txt
```

## 🚀 الاستخدام

### الوضع التفاعلي
```bash
python silver_hand.py
```

### سطر الأوامر
```bash
# فحص منفذ واحد
python -m silver_hand scan -t 192.168.1.1 -p 80

# فحص نطاق من المنافذ
python -m silver_hand scan -t 192.168.1.1 -p 1-1000

# فحص منافذ شائعة
python -m silver_hand scan -t 192.168.1.1 --common

# فحص الشبكة
python -m silver_hand network -t 192.168.1.0/24

# توليد تقرير
python -m silver_hand report -o report.html --format html
```

## 📖 الأمثلة

### مثال 1: فحص منافذ خادم ويب
```python
from modules.port_scanner import PortScanner

scanner = PortScanner(timeout=3, threads=50)
results = scanner.scan_ports("192.168.1.100", [80, 443, 8080, 8443])

for port_info in results:
    print(f"Port {port_info['port']}: {port_info['service']}")
```

### مثال 2: فحص الشبكة
```python
from modules.network_scanner import NetworkScanner

scanner = NetworkScanner(timeout=2, threads=50)
hosts = scanner.scan_network("192.168.1.0/24")

print(f"Found {len(hosts)} active hosts:")
for host in hosts:
    print(f"  - {host['ip']} ({host.get('hostname', 'Unknown')})")
```

## 🤝 المساهمة

نرحب بالمساهمات! يرجى اتباع الخطوات التالية:

1. Fork المستودع
2. إنشاء فرع جديد (`git checkout -b feature/AmazingFeature`)
3. Commit التغييرات (`git commit -m 'Add some AmazingFeature'`)
4. Push إلى الفرع (`git push origin feature/AmazingFeature`)
5. فتح Pull Request

## 📜 الترخيص

هذا المشروع مرخص بموجب [MIT License](LICENSE) مع إخلاء مسؤولية أخلاقي.

**ملاحظة هامة:** يجب استخدام هذه الأداة فقط للأغراض الأخلاقية والقانونية. المطور غير مسؤول عن أي استخدام غير قانوني أو غير أخلاقي.

## 👤 المطور

- **Name:** SayerLinux
- **Email:** SayerLinux1@gmail.com
- **GitHub:** [@SayerLinux](https://github.com/SayerLinux)

## 🙏 شكر خاص

شكر خاص لجميع المساهمين والمختبرين الأمنيين الذين ساعدوا في تطوير هذه الأداة.

---

<p align="center">
  <b>⚠️ Use Responsibly | استخدم بمسؤولية ⚠️</b>
</p>

<p align="center">
  Made with ❤️ by SayerLinux
</p>
