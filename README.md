# 🩸 شريان (Shiryan)

منصة رقمية تربط بين المرضى المحتاجين للدم ومتبرعين مؤهلين قريبين منهم، بسرعة وبشكل منظم، بدل البحث العشوائي عبر مجموعات التواصل الاجتماعي.

---

## 📌 المشكل

عندما يحتاج مريض إلى دم من فصيلة معينة، تضطر عائلته إلى نشر الطلب في فيسبوك وواتساب وانتظار من يراه. يضيع الوقت، ولا يصل الطلب دائماً إلى المتبرعين المناسبين.

## 💡 الحل

يجمع **دمي** المتبرعين في مكان واحد. عند قبول أي طلب، يرسل النظام الإشعار فقط إلى المتبرعين المناسبين: فصيلة متوافقة، مدة كافية منذ آخر تبرع، وقريبين من المستشفى.

---

## ✨ المميزات

### للمتبرع
- التسجيل بالفصيلة والمدينة وتاريخ آخر تبرع
- معرفة حالة الأهلية وموعد التبرع القادم
- استقبال إشعارات الطلبات القريبة
- سجل التبرعات

### لطالب الدم (عائلة / مستشفى)
- إنشاء طلب (الفصيلة، المستشفى، عدد الأكياس، درجة الاستعجال)
- تتبع عدد المتجاوبين وحالة الطلب
- مشاركة الطلب برابط مباشر (واتساب وغيره)

### للإدارة
- مراجعة الطلبات وقبولها أو رفضها قبل النشر
- إحصائيات عامة (المتبرعون، الطلبات، الطلبات المغلقة)
- تدبير المستخدمين والمستشفيات

---

## ⚙️ كيف يعمل النظام

عند قبول طلب، يطبق الـ Backend أربعة فلاتر:

1. **توافق الفصيلة:** المتبرعون الذين تتوافق فصيلتهم مع المريض
2. **الأهلية:** من انقضت مدة كافية على آخر تبرع لهم
3. **القرب الجغرافي:** الأقرب إلى المستشفى
4. **التوفر:** استبعاد من وضع حالته "غير متاح"

ثم تُرسل الإشعارات إلى المتبرعين المناسبين فقط عبر مهام Celery في الخلفية.

---

## 🛠️ التقنيات

| الجزء | التقنية |
|-------|---------|
| Backend | Python + Django + Django REST Framework |
| إدارة الحزم والبيئة | uv |
| المصادقة | Simple JWT |
| المهام الخلفية والمجدولة | Celery + Celery Beat + Redis |
| Frontend | Next.js + Tailwind CSS (دعم RTL) |
| قاعدة البيانات | MySQL / PostgreSQL |
| الصلاحيات | Django Groups & Permissions + DRF Permission Classes |
| الإشعارات | Email / SMS / Web Push |
| PWA | تثبيت التطبيق على الموبايل |

---

## 🗂️ هيكلة المشروع

```
dammi/
├── client/                 # Next.js (الواجهة)
├── server/                 # Django REST Framework (الـ API)
│   ├── config/             # settings, urls, celery
│   ├── apps/
│   │   ├── users/
│   │   ├── donors/
│   │   ├── blood_requests/
│   │   ├── donations/
│   │   ├── hospitals/
│   │   └── notifications/
│   ├── manage.py
│   ├── pyproject.toml
│   ├── uv.lock
│   ├── .python-version
│   └── .env.example
└── README.md
```

## 🧱 الجداول الأساسية

`users` · `donors` · `blood_requests` · `donations` · `hospitals` · `notifications`

---

## 🚀 التثبيت والتشغيل

### المتطلبات
- [uv](https://docs.astral.sh/uv/) (يتكفل بتثبيت Python 3.12+ والبيئة الافتراضية)
- Node.js 20.9+
- MySQL أو PostgreSQL
- Redis

### Backend

```bash
cd server
uv sync                         # ينشئ .venv ويثبت الحزم
cp .env.example .env            # ثم أضف SECRET_KEY ومعطيات قاعدة البيانات و Redis
uv run python manage.py migrate
uv run python manage.py createsuperuser
uv run python manage.py runserver
```

لتشغيل الإشعارات والمهام المجدولة، شغّل كل أمر في نافذة طرفية مستقلة داخل مجلد `server`:

```bash
uv run celery -A config worker -l info     # على Windows أضف: --pool=solo
uv run celery -A config beat -l info
```

لإضافة حزمة جديدة:

```bash
uv add <package-name>
```

### Frontend

```bash
cd client
npm install
cp .env.example .env.local
npm run dev
```

---

## 🔒 الخصوصية والأمان

- أرقام الهواتف **غير ظاهرة للعموم**، ولا تُشارك إلا بعد قبول المتبرع للطلب
- كل طلب يمر عبر **مراجعة الإدارة** لتفادي الطلبات الكاذبة
- حماية المعطيات الشخصية وفق القانون المغربي **09-08**

## ⚠️ تنبيه

هذه المنصة **وسيلة مساعدة للتواصل** ولا تعوض المساطر الرسمية. يتم التبرع الفعلي داخل المستشفى أو مركز تحاقن الدم، وشروط الأهلية الطبية يجب أن تُعتمد من مصدر رسمي (المركز الوطني لتحاقن الدم).

---

## 🗺️ خارطة الطريق

- [ ] Auth والأدوار وتسجيل المتبرع
- [ ] الطلبات ومنطق التوافق والأهلية
- [ ] الإشعارات والصفحة العامة للطلبات
- [ ] لوحة الإدارة و PWA
- [ ] شراكة مع مراكز التبرع والجمعيات
- [ ] إشعارات واتساب

## 🤝 المساهمة

المساهمات مرحب بها. افتح **Issue** لاقتراح فكرة أو الإبلاغ عن مشكل، أو أرسل **Pull Request**.

## 📄 الرخصة

MIT
## 📦 المكتبات المستعملة

### Backend

| المكتبة | الدور |
|---------|-------|
| django | إطار العمل الأساسي |
| djangorestframework | بناء الـ API |
| djangorestframework-simplejwt | المصادقة بـ JWT |
| django-cors-headers | السماح للواجهة بالاتصال بالـ API |
| django-environ | قراءة متغيرات البيئة |
| django-filter | تصفية نتائج الطلبات |
| celery[redis] | المهام الخلفية والمجدولة |
| psycopg[binary] | الاتصال بـ PostgreSQL |

```bash
cd server
uv add django djangorestframework djangorestframework-simplejwt django-cors-headers django-environ django-filter "celery[redis]" "psycopg[binary]"
```

### مكتبات اختيارية

| المكتبة | الدور |
|---------|-------|
| pywebpush | إشعارات Web Push |
| drf-spectacular | توثيق الـ API |
| gunicorn | خادم الإنتاج |
| pytest, pytest-django | الاختبارات |
| ruff | فحص الكود وتنسيقه |

```bash
uv add pywebpush drf-spectacular gunicorn
uv add --dev pytest pytest-django ruff
```

### Frontend

| المكتبة | الدور |
|---------|-------|
| next | إطار الواجهة |
| react, react-dom | بناء المكونات |
| tailwindcss | التنسيق ودعم RTL |

```bash
cd client
npm install
```