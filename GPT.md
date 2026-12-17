Yönergeyi inceledim. Öncelikle şunu söyleyeyim: Bu ödev yalnızca bir veri setine Python'da birkaç algoritma uygulayıp sonuç almak değil. Sizden bir sınıflandırma problemi (classification) belirlemeniz, veri setini analiz etmeniz, veriyi modellemeye hazırlamanız, en az iki farklı sınıflandırma algoritmasını uygulamanız ve bu algoritmaların sonuçlarını karşılaştırarak akademik bir rapor hazırlamanız bekleniyor.

Aşağıda ödevi hiç başlamamış bir grup için, ne yapmanız gerektiğini en başından teslim aşamasına kadar anlatıyorum.
1. Öncelikle ödevin genel çerçevesi
Introduction to Data Mining – Project Assignment
Grup büyüklüğü

4–6 öğrenci

Programlama dili

Python veya MATLAB

Model sayısı

En az 2 farklı algoritma

Rapor uzunluğu

En fazla 4 sayfa

Rapor formatı

IEEE, iki sütunlu

Teslim biçimi

Tek sıkıştırılmış arşiv


Son teslim tarihi
21 Aralık 2026 – 09.00

Kaynak: Proje yönergesi, sayfa 1–3. Project_IDM_2026.docx
 Project_IDM_2026.docx
 Project_IDM_2026.docx
 Project_IDM_2026.docx


Ödevde sizden tam olarak ne isteniyor?
Öğretim elemanı size bir veri seti sağlamış. Bu veri setini kullanarak bir sınıflandırma çalışması gerçekleştireceksiniz.

Çalışmanızın temel aşamaları şöyle:
1. Dataset Exploration – Veri setini tanıma
   
   Veri setinin içeriğini, sütunlarını, değişkenlerini, veri dağılımlarını ve sınıf dağılımlarını inceleyeceksiniz.
2. Exploratory Data Analysis (EDA) – Keşifsel veri analizi
   
   Değişkenler arasındaki ilişkileri, dağılımları, eksik değerleri ve veri kalitesini analiz edeceksiniz.
3. Data Preprocessing – Veri ön işleme
   
   Eksik verileri, aykırı değerleri, tekrar eden kayıtları ve model için uygun olmayan özellikleri inceleyip gerekli düzenlemeleri yapacaksınız.
4. Classification – Sınıflandırma
   
   En az iki farklı sınıflandırma algoritmasını Python veya MATLAB kullanarak uygulayacaksınız.
5. Model Evaluation – Model değerlendirme
   
   Algoritmaların performansını uygun metriklerle ölçecek, tablo ve/veya grafiklerle sunacaksınız.
6. Comparison and Interpretation – Karşılaştırma ve yorumlama
   
   Hangi modelin daha başarılı olduğunu ve nedenlerini açıklayacaksınız.
7. Report – Raporlama
   
   Çalışmanın tamamını en fazla dört sayfalık IEEE akademik raporuna dönüştüreceksiniz.
Bu aşamalar yönergedeki Project Work ve Project Report bölümlerine dayanmaktadır. Project_IDM_2026.docx


Burada özellikle önemli bir nokta var: Yönergede algoritmaları uzun uzun teorik olarak anlatmanız istenmiyor. Algoritmaları bu projede nasıl uyguladığınızı, neden seçtiğinizi ve elde ettiğiniz sonuçların ne anlama geldiğini açıklamanız bekleniyor. Sadece kodu çalıştırmak yeterli değil. Project_IDM_2026.docx

2. Projede hangi çalışmaları yapmalısınız?
Şimdi işin teknik kısmına geçelim. Hiç başlamamış olduğunuz için aşağıdaki sırayı takip etmenizi öneriyorum.
Aşama 1: Veri setini tanıma (Dataset Exploration)
İlk olarak size verilen veri setini açıp anlamanız gerekiyor.

Veri setiniz Excel, CSV veya başka bir formatta olabilir. Python kullanacaksanız genellikle pandas ile okuyabilirsiniz.

Öncelikle şu sorulara cevap bulmalısınız:
- Veri setinde kaç satır ve kaç sütun var?
- Her sütun neyi temsil ediyor?
- Hangi değişkenler sayısal, hangileri kategorik?
- Hangi sütun sınıflandırılacak sonucu temsil ediyor?
- Sınıflandırılacak değişken hangi sınıflardan oluşuyor?
- Her sınıftan kaç tane kayıt var?
- Veri setinde eksik değer bulunuyor mu?
Önemli: Target Variable (Hedef Değişken)

Bu projenin en önemli noktalarından biri hedef değişkeni belirlemek.

Sınıflandırma yapacağınız için tahmin etmek istediğiniz bir sonuç değişkeni bulunmalı.

Örneğin:
Veri seti	Tahmin edilecek değişken
Müşteri verileri	Müşteri ürünü satın alacak mı?
Hastane verileri	Hastalık var mı/yok mu?
Öğrenci verileri	Öğrenci başarılı mı/başarısız mı?
Kredi verileri	Kredi geri ödenecek mi?
Bunlar yalnızca örnek. Sizin hedef değişkeniniz öğretim elemanının sağladığı veri setine göre belirlenmeli.

Bu aşamanın çıktısı: Veri setini tanıdığınız, değişkenleri açıkladığınız ve hangi değişkeni tahmin edeceğinize karar verdiğiniz bir analiz.
Aşama 2: Keşifsel veri analizi (EDA)
EDA, verinin yapısını anlamak için yaptığınız istatistiksel ve görsel analizlerdir.

Burada sadece veriyi açıp sütunlarına bakmanız yeterli değil. Değişkenlerin nasıl dağıldığını ve birbirleriyle nasıl ilişkili olduğunu da incelemelisiniz.

Örneğin:


1. Değişken dağılımları

Sayısal değişkenlerin dağılımlarını histogramlarla inceleyin. Hangi değerler daha sık görülüyor?




2. Sınıf dağılımları

Hedef değişkende her sınıftan kaç kayıt olduğunu gösterin. Sınıflar dengeli mi?




3. Değişkenler arası ilişkiler

Korelasyon matrisi veya uygun grafiklerle değişkenlerin birbirleriyle ilişkilerini inceleyin.




4. Veri kalitesi

Eksik değerler, tekrar eden kayıtlar ve aykırı değerleri inceleyin.



Bu grafiklerin hepsini rapora koymak zorunda değilsiniz. Dört sayfa sınırınız olduğu için en anlamlı olanları seçmelisiniz.

Bu aşamanın çıktısı: Veri setinizin genel özelliklerini gösteren istatistikler ve birkaç anlamlı grafik.
Aşama 3: Veri ön işleme (Data Preprocessing)
Bu aşamada verinizi sınıflandırma algoritmalarının kullanabileceği hâle getiriyorsunuz.

Yönerge özellikle şu konuları incelemenizi istiyor:
Kontrol	Ne yapacaksınız?
Missing Values	Eksik değer var mı? Nasıl ele alınmalı?
Outliers	Aşırı veya olağandışı değerler var mı?
Duplicates	Tekrar eden satırlar var mı?
Feature Relevance	Tahmin için gerekli olmayan sütunlar var mı?
Data Types	Değişken türleri uygun mu?
Bunlara ek olarak veri setiniz gerektiriyorsa:
- Kategorik değişkenleri sayısal formata dönüştürün (Encoding).
- Ölçeklendirme gerektiren algoritmalar için standardizasyon veya normalizasyon uygulayın.
- Veriyi eğitim ve test kümelerine ayırın.
- Sınıf dağılımı dengesizse stratified split gibi uygun yöntemleri değerlendirin.
Bir önemli teknik ayrıntı: Ölçeklendirme ve eksik değer doldurma gibi işlemlerin parametrelerini yalnızca eğitim verisinden öğrenip test verisine uygulamalısınız. Böylece test verisinden modelin eğitimine bilgi sızmasını önlersiniz.

Her değişkeni gelişigüzel silmeyin. Bir veriyi neden temizlediğinizi veya neden koruduğunuzu açıklayabilmelisiniz.

Bu aşamanın çıktısı: Temizlenmiş ve modellerin eğitiminde kullanılmaya hazır veri seti.
Aşama 4: En az iki sınıflandırma algoritması uygulama
Zorunlu koşul
En az iki farklı classification algorithm uygulamanız gerekiyor. Hangi algoritmaları seçeceğinize veri setini inceledikten sonra karar vermelisiniz.

Başlangıç için değerlendirilebilecek algoritmalar:


1. Decision Tree (Karar Ağacı)

Verileri kurallara göre dallara ayırarak sınıflandırma yapar. Sonuçları yorumlamak görece kolaydır.




2. Random Forest (Rastgele Orman)

Birden fazla karar ağacının sonuçlarını birleştirir. Karar ağacıyla karşılaştırma yapmak için değerlendirilebilir.




3. Logistic Regression

Özellikle kategorik sınıf tahmini için kullanılan temel bir sınıflandırma yaklaşımıdır.




4. K-Nearest Neighbors (KNN)

Yeni bir örneği, kendisine en yakın gözlemlerin sınıflarına göre sınıflandırır.



Benim başlangıç önerim, veri setiniz uygunsa Decision Tree ve Random Forest ile ilerlemeniz. Böylece iki modeli karşılaştırmak ve sonuçları yorumlamak daha kolay olabilir.

Ancak bu henüz kesin karar değil. Veri setinizin büyüklüğünü, değişken türlerini ve hedef değişkenini görmeden en doğru algoritma seçimini yapamayız.

İki algoritma için de aynı veri bölme yöntemini ve aynı test verisini kullanmanız, karşılaştırmanızın anlamlı olması açısından önemlidir.
Aşama 5: Modelleri değerlendirme (Model Evaluation)
İki algoritmayı çalıştırdıktan sonra hangisinin daha iyi olduğunu değerlendirmeniz gerekiyor.

Bunun için performans metrikleri kullanacaksınız.

En sık kullanılanlar:
Metrik	Ne anlama geliyor?
Accuracy	Doğru tahminlerin toplam tahminlere oranı
Precision	Pozitif tahminlerin ne kadarının doğru olduğu
Recall	Gerçek pozitif örneklerin ne kadarının bulunduğu
F1-Score	Precision ve Recall arasındaki dengeli ölçüm
Confusion Matrix	Doğru ve yanlış sınıflandırmaları gösterir
Örneğin iki modelin sonuçlarının şöyle olduğunu varsayalım:
Performans	Decision Tree	Random Forest
Accuracy	%82	%89
Precision	%80	%87
Recall	%78	%86
F1-Score	%79	%86
Bu tablo tamamen örnektir; gerçek proje sonuçları değildir.

Bu durumda Random Forest daha başarılı görünüyor diyebilirsiniz. Ancak yalnızca Accuracy değerine bakmak doğru olmayabilir.

Örneğin sınıf dağılımı dengesizse F1-Score, sınıf bazlı Recall ve Confusion Matrix gibi sonuçları da değerlendirmeniz gerekir.

En önemli nokta: Sonuçları sadece tablo hâlinde vermek yeterli değil. Sonuçların neden böyle olduğunu açıklamalısınız.

Örneğin:
- Random Forest neden daha iyi sonuç vermiş olabilir?
- Hangi sınıfta daha fazla yanlış tahmin yapılmış?
- Decision Tree hangi açıdan avantajlı?
- Veri setindeki dengesiz sınıf dağılımı modelleri etkilemiş olabilir mi?
Bunları tartışmanız bekleniyor.
3. Akademik rapor nasıl hazırlanmalı?
Burası ödevin çok önemli bir kısmı. Teknik çalışma bittikten sonra bunu akademik makale formatında Word belgesine dönüştüreceksiniz.

Yönergeye göre:
- Word belgesi (.docx) olmalı.
- IEEE akademik makale formatı kullanılmalı.
- İki sütunlu (double-column) düzen olmalı.
- En fazla dört sayfa olmalı.
- Belirtilen bölümlerin tamamı bulunmalı.
IEEE Paper Template bağlantısı yönergede verilmiş. Hazırlığa başlamadan önce bu şablonu temel almanızı öneririm. Project_IDM_2026.docx

Raporda bulunması zorunlu bölümler
Aşağıdaki sıra sizin için raporun iskeleti olabilir.
1. Abstract
Zorunlu
Çalışmanın kısa özeti.

Burada şu üç konuyu anlatmalısınız:
- Çalışmanın amacı.
- Kullanılan yöntemler.
- Elde edilen temel sonuçlar.
Abstract bölümünü çalışmanın sonuçları belli olduktan sonra yazmanız daha doğru olur.

2. Introduction
Zorunlu
Çalışmanın giriş bölümü.

Şunları açıklamalısınız:
- Hangi problemi çözüyorsunuz?
- Bu problem neden önemli?
- Çalışmanızın amacı nedir?
- Hangi sınıflandırma problemini ele alıyorsunuz?

3. Dataset and Methodology
Zorunlu
Burası teknik çalışmanızı anlattığınız bölüm.

Şunlar bulunmalı:
- Veri setinin tanımı ve özellikleri.
- Veri seti üzerinde yaptığınız EDA.
- Veri ön işleme adımları.
- Seçtiğiniz iki sınıflandırma algoritması.
- Algoritmaları neden seçtiğiniz.
Algoritmaların genel teorisini uzun uzun yazmak yerine kendi uygulamanıza odaklanın.

4. Experimental Results
Zorunlu
Deney sonuçları.

Şunları göstermelisiniz:
- İki modelin performans değerleri.
- Accuracy, Precision, Recall, F1 gibi uygun metrikler.
- Gerekli grafikler ve tablolar.
- Modellerin karşılaştırılması.

5. Discussion and Conclusion
Zorunlu
Tartışma ve sonuç.

Şu sorulara cevap vermelisiniz:
- Hangi algoritma daha başarılı?
- Sonuçlar ne ifade ediyor?
- Çalışma sırasında hangi zorluklar yaşandı?
- Çalışma ileride nasıl geliştirilebilir?

6. References
Zorunlu
Kullandığınız ve raporunuzda atıf yaptığınız akademik makaleler, kitaplar ve diğer kaynaklar.

Kaynaklarınızı IEEE formatına uygun olarak düzenlemelisiniz.

7. Contributions of Group Members and AI Usage Statement
Özellikle zorunlu
Bu bölüm raporun sonunda yer almalı.

Her grup üyesinin somut katkısını ayrı ayrı belirtmelisiniz. Örneğin:
- Literature review
- Data analysis
- Coding
- Model evaluation
- Report writing
Ayrıca ChatGPT, Claude veya Gemini gibi yapay zekâ araçlarını kullandıysanız hangi aracın hangi aşamada ve hangi amaçla kullanıldığını açıklamalısınız.

Hiçbir üretken yapay zekâ aracı kullanılmadıysa yönergede verilen şu cümleyi aynen yazmalısınız:

No generative AI tools were used in this project.


Bu son bölüm çok önemli. Atlamayın. Ayrıca her grup üyesinin yaptığı çalışmanın gerçek ve somut biçimde yazılması gerekiyor. Project_IDM_2026.docx

Dört sayfaya nasıl sığdıracaksınız?
Benim önerdiğim yaklaşık sayfa dağılımı şöyle:
Bölüm	Önerilen alan
Abstract	0,2 sayfa
Introduction	0,4 sayfa
Dataset and Methodology	1 sayfa
Experimental Results	1 sayfa
Discussion and Conclusion	0,6 sayfa
References ve katkı/AI beyanı	0,8 sayfa
Toplam	4 sayfa
Bu dağılım öğretim elemanının zorunlu tuttuğu bir ölçü değil, dört sayfa sınırını aşmamak için benim önerim.
4. Grup çalışmasını nasıl bölmelisiniz?
Grubunuzun tamamlandığını, ancak henüz çalışmaya başlamadığınızı söylediniz. Bence ilk yapmanız gereken işlerden biri görev dağılımı yapmak.

Grubunuz 4–6 kişi olabildiği için şöyle bir dağılım kullanabilirsiniz.
Görev	Sorumluluk
1. Üye	Proje koordinasyonu, veri setini inceleme, problem tanımı
2. Üye	EDA ve grafikler, veri kalitesinin analizi
3. Üye	Veri ön işleme, özelliklerin hazırlanması
4. Üye	Birinci sınıflandırma algoritması
5. Üye	İkinci sınıflandırma algoritması ve karşılaştırma
6. Üye	Sonuçların yorumlanması, rapor düzenleme ve kod kontrolü
Grubunuz dört veya beş kişiyse görevleri birleştirebilirsiniz. Önemli olan tüm aşamaların bir sorumlusu olması.

Ancak bir uyarım var: Bu dağılım, herkesin yalnızca kendi bölümünü yapıp diğerlerinden habersiz kalması anlamına gelmemeli. Özellikle model sonuçlarını ve raporu bütün grup birlikte kontrol etmeli.

Ayrıca katkı beyanında kimin ne yaptığını gerçek görev dağılımınıza göre yazmalısınız.
5. Teslimde neler olacak?
Yönergeye göre iki dosyayı tek bir sıkıştırılmış arşiv içinde teslim etmeniz gerekiyor.
Teslim edilecek arşiv örneği
Group_Representative_Full_Name.zip

Örnek arşiv yapısı


Project_Report.docx

IEEE formatında, en fazla 4 sayfalık rapor.
Project_Code.py veya Project_Code.m

Projede kullanılan Python veya MATLAB kodu.

Dataset dosyasını arşive koymayın.

Teslim kuralları:
1. Rapor Word formatında olmalı.
2. Kod dosyası teslim edilmeli.
3. İkisi tek bir sıkıştırılmış arşiv içinde olmalı.
4. Veri seti dosyası arşive eklenmemeli.
5. Yalnızca grup temsilcisi yükleme yapmalı.
6. Teslim adresi online.yildiz.edu.tr.
Burada küçük ama önemli bir ayrıntı var: Dosya adlandırmasında yönergenin iki sayfası arasında farklı ifadeler kullanılmış. Birinci sayfada temsilcinin tam adı ve kısa proje başlığı, son sayfada ise Group_Representative_Full_Name formatı yazıyor. Bu nedenle dosya adını belirlerken öğretim elemanına danışmanız en doğrusu. Project_IDM_2026.docx
 Project_IDM_2026.docx

Son teslim
Çok önemli

21 Aralık 2026
Saat 09.00

Yönergeye göre sistem bu saatte kapanacak. E-posta ile geç teslimlerde günlük 40 puan ceza belirtilmiş. Bu nedenle son güne bırakmamanızı öneririm. Project_IDM_2026.docx


6. Öğretim elemanı projeyi hangi kriterlere göre değerlendirecek?
Bu bölüm önemli çünkü neye ağırlık vermeniz gerektiğini gösteriyor.

Yönergede beş değerlendirme kriteri sayılmış:
Değerlendirme kriteri	Sizin dikkat etmeniz gereken
Data analysis and preprocessing	Veriyi doğru analiz etmek ve temizleme kararlarını açıklamak
Method selection	Seçilen algoritmaların probleme uygun olması ve seçimin gerekçelendirilmesi
Model evaluation	Performans ölçümlerinin doğru yapılması ve karşılaştırılması
Interpretation and discussion	Sonuçları yorumlamak, sadece sayıları vermemek
Academic writing and format	Raporun IEEE biçiminde ve akademik standartlara uygun olması
Project_IDM_2026.docx
Benim buradan çıkardığım en önemli sonuç şu: Çok karmaşık algoritmalar kullanmak zorunda değilsiniz. İki algoritmayı düzgün uygulamak, doğru değerlendirmek ve sonuçları iyi yorumlamak daha önemli.
7. Şu an nasıl ilerlemelisiniz? Size önerdiğim çalışma takvimi
Bugün 16 Aralık 2026. Son teslim 21 Aralık sabahı olduğundan yaklaşık beş günlük bir süreniz var.

Bu nedenle bence ilk günden itibaren planlı çalışmalısınız.
16–20 Aralık çalışma planı
1. 16 Aralık – Hazırlık ve veri setini anlama
   - Herkesin görevini belirleyin.
   - Veri setini bütün grup üyeleriyle paylaşın.
   - Veri setindeki değişkenleri inceleyin.
   - Target Variable belirleyin.
   - Projenin problem tanımını oluşturun.
2. 17 Aralık – EDA ve preprocessing
   - Eksik değerleri inceleyin.
   - Sınıf dağılımını analiz edin.
   - Grafik ve istatistikleri oluşturun.
   - Gerekli veri temizleme işlemlerini yapın.
   - Eğitim ve test verilerini hazırlayın.
3. 18 Aralık – Sınıflandırma modelleri
   - Birinci algoritmayı uygulayın.
   - İkinci algoritmayı uygulayın.
   - Performans metriklerini hesaplayın.
   - Confusion Matrix ve gerekli grafikleri oluşturun.
4. 19 Aralık – Karşılaştırma ve raporlama
   - İki algoritmanın sonuçlarını karşılaştırın.
   - Hangi modelin daha iyi olduğunu yorumlayın.
   - Introduction, Methodology ve Results bölümlerini hazırlayın.
   - Raporun ilk sürümünü tamamlayın.
5. 20 Aralık – Son kontrol ve teslim hazırlığı
   - Raporun IEEE formatını kontrol edin.
   - Dört sayfa sınırını kontrol edin.
   - Katkı ve AI beyanını ekleyin.
   - Kodun baştan sona çalıştığından emin olun.
   - Word ve kod dosyalarını tek ZIP içine koyun.
   - Grup temsilcisi yükleme işlemini mümkün olduğunca erken yapsın.

8. Henüz başlamamış olmanız nedeniyle şu anda yapmanız gereken ilk 5 şey
Bence şu anda algoritma seçmekle veya rapor yazmakla başlamayın. Önce şu beş işi tamamlayın:
Başlangıç kontrol listesi
0/5

[ ] Öğretim elemanının verdiği veri setinin bütün grup üyelerine ulaştığından emin olun.
[ ] Grup üyelerinin görev dağılımını yapın.
[ ] Veri setini açarak satır, sütun, değişken ve hedef değişken bilgisini inceleyin.
[ ] Python mı MATLAB mı kullanacağınıza ortak karar verin.
[ ] Proje için bir çalışma klasörü oluşturup veri analizi, kod, grafik ve rapor dosyalarını düzenleyin.

9. Benim önerim: Projeyi birlikte adım adım oluşturalım
Burada önemli bir eksik var: Şu an bana yüklediğiniz dosya yalnızca proje yönergesi (Project_IDM_2026.docx). Yönergede kullanılacak veri setinin ayrıca eklendiği belirtiliyor, ancak veri seti dosyası henüz elimde görünmüyor. Project_IDM_2026.docx


Veri seti olmadan hangi algoritmaların en uygun olacağını, hangi değişkenin hedef olarak seçilmesi gerektiğini ve hangi analizlerin yapılacağını kesinleştiremeyiz.

Bence bundan sonraki en doğru adım veri setini de buraya yüklemeniz. Sonrasında şu çalışmaları gerçek veriniz üzerinden birlikte yürütebiliriz:
1. Veri setini inceleyip ne anlattığını ve hangi problemi çözebileceğinizi belirleriz.
2. Target Variable ve bağımsız değişkenleri belirleriz.
3. EDA aşamasında hangi analizleri ve grafikleri yapacağınızı çıkarırız.
4. Eksik değerler, aykırı değerler ve veri temizleme kararlarını veririz.
5. Veri setinize en uygun iki sınıflandırma algoritmasını seçeriz.
6. Python kodunu oluşturup modelleri çalıştırır, performanslarını karşılaştırırız.
7. Sonuçları dört sayfalık IEEE raporuna dönüştürürüz.
Böylece yalnızca ödevin ne istediğini anlamış olmazsınız; grubunuzun doğrudan uygulayabileceği, yönergeyle uyumlu bir proje planına da sahip olursunuz.