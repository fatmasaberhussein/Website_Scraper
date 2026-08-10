# Website Scraper
# أداة استخراج بيانات من مواقع الويب

## 📌 Project Description
## 📌 وصف المشروع

## 🎯 Project Goal
## 🎯 هدف المشروع

## 🛠️ Technologies Used
## 🛠️ التقنيات المستخدمة

## 📦 Requirements
## 📦 متطلبات المشروع

## ⚙️ How It Works
## ⚙️ كيف يعمل المشروع

## ▶️ How to Run
## ▶️ كيفية تشغيل المشروع

## 📊 Data Extracted
## 📊 البيانات المستخرجة

## 🧠 What I Learned
## 🧠 ما تعلمته

## 🔮 Future Improvements
## 🔮 التحسينات المستقبلية  

# Website Scraper

**أداة استخراج بيانات من مواقع الويب**

A simple Python web scraping project that extracts book information from the first page of Books to Scrape.
**مشروع بسيط لاستخراج بيانات من الويب باستخدام Python، ويستخرج معلومات الكتب من الصفحة الأولى لموقع Books to Scrape.**

## 📌 Project Description

**وصف المشروع**

This project uses Python to send an HTTP request to a website, retrieve its HTML content, parse the page with BeautifulSoup, and extract useful information from each book.
**يستخدم هذا المشروع Python لإرسال طلب HTTP إلى موقع ويب، واستقبال محتوى HTML الخاص به، وتحليل الصفحة باستخدام BeautifulSoup، واستخراج معلومات مفيدة من كل كتاب.**

### The scraper currently collects:

**أداة الاستخراج تجمع حاليًا:**

* Book title
  **عنوان الكتاب**

* Book price
  **سعر الكتاب**

* Book rating
  **تقييم الكتاب**

## 🎯 Project Goal

**هدف المشروع**

The goal of this project is to practice the fundamentals of web scraping with Python and understand how to:
**الهدف من هذا المشروع هو التدريب على أساسيات استخراج البيانات من الويب باستخدام Python وفهم كيفية:**

* Send HTTP requests using `requests`
  **إرسال طلبات HTTP باستخدام مكتبة `requests`**

* Read and parse HTML content
  **قراءة وتحليل محتوى HTML**

* Inspect HTML elements and identify the required tags and attributes
  **فحص عناصر HTML وتحديد الـ Tags والـ Attributes المطلوبة**

* Extract specific data using BeautifulSoup
  **استخراج بيانات محددة باستخدام BeautifulSoup**

* Loop through multiple items
  **التكرار على عدة عناصر باستخدام Loop**

* Handle text encoding
  **التعامل مع ترميز النصوص**

* Organize a Python project using a virtual environment
  **تنظيم مشروع Python باستخدام بيئة افتراضية**

## 🛠️ Technologies Used

**التقنيات المستخدمة**

* Python 3.14
  **لغة Python الإصدار 3.14**

* Requests
  **مكتبة Requests لإرسال طلبات HTTP**

* BeautifulSoup4
  **مكتبة BeautifulSoup4 لتحليل HTML واستخراج البيانات**

* HTML
  **لغة بناء صفحات الويب**

* Git
  **نظام التحكم في الإصدارات Git**

* GitHub
  **منصة استضافة وإدارة المشاريع البرمجية GitHub**

## 📦 Requirements

**متطلبات المشروع**

The project uses the following Python packages:
**يستخدم المشروع حزم Python التالية:**

* `requests`
  **مكتبة requests**

* `beautifulsoup4`
  **مكتبة beautifulsoup4**

The package versions are listed in `requirements.txt`.
**إصدارات الحزم موجودة في ملف `requirements.txt`.**

## ⚙️ How It Works

**كيف يعمل المشروع**

The scraper follows these main steps:
**تتبع أداة الاستخراج الخطوات الرئيسية التالية:**

1. Define the website URL.
   **تحديد رابط الموقع.**

2. Send a request to the website using `requests`.
   **إرسال طلب إلى الموقع باستخدام `requests`.**

3. Detect the response encoding.
   **اكتشاف ترميز الاستجابة.**

4. Parse the HTML using `BeautifulSoup`.
   **تحليل HTML باستخدام `BeautifulSoup`.**

5. Find all book elements on the page.
   **العثور على جميع عناصر الكتب الموجودة في الصفحة.**

6. Loop through each book.
   **التكرار على كل كتاب.**

7. Extract the title, price, and rating.
   **استخراج العنوان والسعر والتقييم.**

8. Display the extracted information in the terminal.
   **عرض البيانات المستخرجة في الـ Terminal.**

## ▶️ How to Run

**كيفية تشغيل المشروع**

Clone the repository:
**استنسخ المستودع:**

`git clone https://github.com/fatmasaberhussein/Website_Scraper.git`

Move into the project directory:
**انتقل إلى مجلد المشروع:**

`cd Website_Scraper`

Create a virtual environment:
**أنشئ بيئة افتراضية:**

`python -m venv .venv`

Activate the virtual environment on Windows PowerShell:
**فعّل البيئة الافتراضية على Windows PowerShell:**

`.venv\Scripts\Activate.ps1`

Install the required packages:
**ثبّت الحزم المطلوبة:**

`python -m pip install -r requirements.txt`

Run the scraper:
**شغّل أداة استخراج البيانات:**

`python scraper.py`

## 📊 Data Extracted

**البيانات المستخرجة**

For each book, the scraper displays:
**يعرض الـ Scraper لكل كتاب:**

`Title: A Light in the Attic`
**العنوان: A Light in the Attic**

`Price: £51.77`
**السعر: £51.77**

`Rating: Three`
**التقييم: Three**

The current version extracts 20 books from the first page of the website.
**الإصدار الحالي يستخرج 20 كتابًا من الصفحة الأولى للموقع.**

## 🧠 What I Learned

**ما تعلمته**

Through this project, I practiced:
**من خلال هذا المشروع، تدربت على:**

* Working with HTTP requests
  **التعامل مع طلبات HTTP**

* Understanding HTML structure
  **فهم هيكل HTML**

* Using browser Inspect tools to locate data
  **استخدام أدوات Inspect في المتصفح لتحديد أماكن البيانات**

* Finding HTML elements with BeautifulSoup
  **العثور على عناصر HTML باستخدام BeautifulSoup**

* Working with tags and attributes
  **التعامل مع الـ Tags والـ Attributes**

* Using loops to process multiple elements
  **استخدام Loops لمعالجة عدة عناصر**

* Understanding text encoding
  **فهم ترميز النصوص**

* Using virtual environments
  **استخدام البيئات الافتراضية**

* Managing dependencies with `requirements.txt`
  **إدارة الاعتماديات باستخدام `requirements.txt`**

* Using Git and GitHub to version and publish a project
  **استخدام Git وGitHub لإدارة إصدارات المشروع ونشره**

## 🔮 Future Improvements

**التحسينات المستقبلية**

Possible future improvements include:
**تشمل التحسينات المستقبلية المحتملة:**

* Scraping multiple pages
  **استخراج البيانات من عدة صفحات**

* Saving the extracted data to a CSV file
  **حفظ البيانات المستخرجة في ملف CSV**

* Adding error handling
  **إضافة معالجة للأخطاء**

* Allowing the user to choose what data to extract
  **السماح للمستخدم باختيار البيانات التي يريد استخراجها**

* Improving the project structure
  **تحسين هيكل المشروع**
