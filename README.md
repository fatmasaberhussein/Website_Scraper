
# Website Scraper V2
# أداة استخراج بيانات من مواقع الويب

A Python web scraping project that extracts book information from all available pages of [Books to Scrape](https://books.toscrape.com/), displays the results, and saves them to a CSV file.

مشروع لاستخراج بيانات الكتب باستخدام Python من جميع صفحات موقع Books to Scrape، وعرض النتائج وحفظها في ملف CSV.

## 📌 Project Description | وصف المشروع

Website Scraper is a Python project that collects book information from a website using HTTP requests and HTML parsing.

The project uses Requests to retrieve web pages and BeautifulSoup to extract book information.

أداة Website Scraper هي مشروع Python لجمع بيانات الكتب من موقع ويب، باستخدام طلبات HTTP وتحليل صفحات HTML.

يستخدم المشروع مكتبة Requests لجلب صفحات الموقع، ومكتبة BeautifulSoup لاستخراج بيانات الكتب.

## 🎯 Project Features | مميزات المشروع

- Extracts book information from all available pages.
- Automatically navigates through pagination.
- Extracts book titles, prices, and ratings.
- Handles common request and connection errors.
- Displays extracted data in the terminal.
- Saves extracted data into a CSV file.
- Includes automated tests using pytest.

---

- استخراج بيانات الكتب من جميع الصفحات المتاحة.
- الانتقال تلقائيًا بين صفحات الموقع.
- استخراج عناوين الكتب وأسعارها وتقييماتها.
- التعامل مع أخطاء الاتصال وطلبات HTTP الشائعة.
- عرض البيانات المستخرجة في نافذة الأوامر.
- حفظ البيانات في ملف CSV.
- يحتوي المشروع على اختبارات آلية باستخدام pytest.

## 🛠️ Technologies Used | التقنيات المستخدمة

- Python 3.14
- Requests
- BeautifulSoup4
- CSV
- HTML
- Git
- GitHub
- pytest (for testing)

## 📦 Requirements | متطلبات المشروع

The required packages are listed in `requirements.txt`:

- `requests`
- `beautifulsoup4`

For running the automated tests, install pytest separately:

```bash
python -m pip install pytest
```

الحزم الأساسية موجودة في ملف `requirements.txt`.

لتشغيل الاختبارات الآلية، يجب تثبيت pytest بشكل منفصل.

## ⚙️ How It Works | كيف يعمل المشروع

1. Defines the website starting URL.
2. Sends HTTP requests using Requests.
3. Handles request errors and detects response encoding.
4. Parses the HTML content using BeautifulSoup.
5. Extracts the title, price, and rating of each book.
6. Finds the next page automatically.
7. Repeats the process until all available pages are processed.
8. Displays the extracted information.
9. Saves the collected data into `books.csv`.

---

1. تحديد رابط بداية الموقع.
2. إرسال طلبات HTTP باستخدام Requests.
3. معالجة أخطاء الطلبات واكتشاف ترميز الاستجابة.
4. تحليل HTML باستخدام BeautifulSoup.
5. استخراج عنوان الكتاب وسعره وتقييمه.
6. العثور تلقائيًا على رابط الصفحة التالية.
7. تكرار العملية حتى الانتهاء من جميع الصفحات المتاحة.
8. عرض البيانات المستخرجة.
9. حفظ البيانات في ملف `books.csv`.

## ▶️ How to Run | كيفية تشغيل المشروع

### 1. Clone the repository | استنساخ المشروع

```bash
git clone https://github.com/fatmasaberhussein/Website_Scraper.git
cd Website_Scraper
```

### 2. Create a virtual environment | إنشاء بيئة افتراضية

```bash
python -m venv .venv
```

### 3. Activate the environment on Windows | تفعيل البيئة على Windows

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install dependencies | تثبيت المكتبات

```bash
python -m pip install -r requirements.txt
```

### 5. Run the scraper | تشغيل أداة الاستخراج

```bash
python scraper.py
```

The program displays the extracted books and saves the results to `books.csv` in the project directory.

يعرض البرنامج بيانات الكتب المستخرجة ويحفظها في ملف `books.csv` داخل مجلد المشروع.

## 📊 Data Extracted | البيانات المستخرجة

The scraper collects the following information for each book:

- `title`: Book title
- `price`: Book price
- `rating`: Book rating

يجمع المشروع البيانات التالية لكل كتاب:

- `title`: عنوان الكتاب
- `price`: سعر الكتاب
- `rating`: تقييم الكتاب

In the current test run, the scraper successfully extracted 1,000 books from the available pages of Books to Scrape.

في آخر تشغيل تجريبي، نجح المشروع في استخراج 1000 كتاب من صفحات الموقع المتاحة.

The number of extracted books may change if the website content changes.

قد يتغير عدد الكتب المستخرجة إذا تغير محتوى الموقع.

## 💾 CSV Export | حفظ البيانات

The extracted data is saved in:

```text
books.csv
```

The CSV file uses UTF-8 with BOM encoding (`utf-8-sig`) to improve compatibility with spreadsheet applications such as Microsoft Excel.

يُحفظ الملف بترميز UTF-8 مع BOM لتحسين توافقه مع برامج الجداول الإلكترونية مثل Microsoft Excel.

## 🧪 Testing | الاختبارات

The project includes automated tests covering the main scraping functionality, pagination, error handling, and CSV export.

Run the tests using:

```bash
python -m pytest -v
```

يحتوي المشروع على اختبارات آلية تغطي وظائف استخراج البيانات، والتنقل بين الصفحات، ومعالجة الأخطاء، وحفظ CSV.

لتشغيل الاختبارات:

```bash
python -m pytest -v
```

The current development version has passed 21 automated tests.

اجتاز إصدار التطوير الحالي 21 اختبارًا آليًا.

## 📁 Project Structure | هيكل المشروع

```text
Website_Scraper/
│
├── scraper.py
├── requirements.txt
├── README.md
├── .gitignore
├── books.csv
│
└── tests/
    └── test_scraper.py
```

## 🧠 What I Learned | ما تعلمته

Through this project, I practiced:

- Sending HTTP requests.
- Parsing HTML with BeautifulSoup.
- Extracting structured information from web pages.
- Handling pagination.
- Managing request and connection errors.
- Saving structured data into CSV files.
- Writing automated tests with pytest.
- Organizing and improving a Python project.
- Using Git and GitHub for version control.

من خلال المشروع، تدربت على:

- إرسال طلبات HTTP.
- تحليل HTML باستخدام BeautifulSoup.
- استخراج البيانات المنظمة من صفحات الويب.
- التعامل مع تعدد الصفحات.
- معالجة أخطاء الاتصال والطلبات.
- حفظ البيانات في ملفات CSV.
- كتابة الاختبارات الآلية باستخدام pytest.
- تنظيم وتطوير مشاريع Python.
- استخدام Git وGitHub لإدارة إصدارات المشروع.

## 🔮 Future Improvements | التحسينات المستقبلية

Possible future improvements:

- Allow users to specify a custom website URL.
- Allow users to choose which information to extract.
- Add command-line options.
- Support exporting data to additional formats.
- Improve logging and reporting.

تحسينات مستقبلية ممكنة:

- السماح للمستخدم بإدخال رابط موقع مخصص.
- إتاحة اختيار البيانات المطلوب استخراجها.
- إضافة خيارات للتحكم من خلال سطر الأوامر.
- دعم تصدير البيانات إلى صيغ أخرى.
- تحسين نظام تسجيل الأخطاء والتقارير.
