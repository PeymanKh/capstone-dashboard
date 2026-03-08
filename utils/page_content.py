"""Content definitions for the EV charging stations dashboard."""

from __future__ import annotations

from utils.i18n import get_language


PAGE_CONTENT = {
    "en": {
        "about": {
            "title": "About",
            "eyebrow": "Project Overview",
            "overview": {
                "title": "Decision Support Model for Electric Vehicle Charging Station Location Selection",
                "body": "This dashboard presents a data analysis for a decision support model focused on electric vehicle charging station location selection. The aim of the project is to evaluate how well the existing EV charging infrastructure aligns with areas of high vehicle activity. By combining traffic sensor data with information on charging stations and vehicle trends, the dashboard reveals patterns and insights that can support more informed decisions about where future charging infrastructure may be needed.",
            },
            "data_description": {
                "title": "Data Description",
                "description": "This dashboard integrates multiple publicly available datasets to analyze EV infrastructure and traffic demand patterns.",
                "sources": [
                    {
                        "title": "EV Infrastructure Data",
                        "source": "Istanbul Metropolitan Municipality",
                        "url": "https://data.ibb.gov.tr/",
                        "description": "This dataset contains detailed information about electric vehicle charging infrastructure, including charging station locations, operators, brands, socket types, and power levels. Geographic coordinates are used to visualize the spatial distribution of charging stations.",
                    },
                    {
                        "title": "Traffic Sensor Data",
                        "source": "TÜİK",
                        "url": "https://veriportali.tuik.gov.tr/en",
                        "description": "This dataset includes 36 million traffic records collected from fixed traffic sensors. Each observation records the number of vehicles detected, traffic speed statistics, and the related location and time. These measurements provide insight into traffic intensity across different areas and time periods.",
                    },
                    {
                        "title": "Registered Vehicle Statistics",
                        "source": "Istanbul Metropolitan Municipality",
                        "url": "https://data.ibb.gov.tr/",
                        "description": "This dataset provides yearly statistics on registered vehicles in Turkey by fuel type, including gasoline, diesel, LPG, hybrid, and electric vehicles. It helps illustrate the growth of electric vehicles over time and provides context for the rising importance of charging infrastructure.",
                    },
                ],
            },
            "team": {
                "title": "Team Members",
                "description": "",
                "members": [
                    {"name": "Itır Berber", "role": "Student"},
                    {"name": "Eslem Türkoğlu", "role": "Student"},
                    {"name": "Mustafa Talha Kaynar", "role": "Student"},
                    {"name": "Peyman Khodabandehlouei", "role": "Student"},
                ],
                "professors": [
                    {"name": "Assoc. Prof. Adnan Çorum", "role": "Advisor"},
                    {"name": "Assist. Prof. Betül Erdoğdu", "role": "Advisor"},
                ],
            },
        },
        "ev_adoption": {
            "title": "EV Data Analysis",
            "subtitle": "Prepared structure for EV-related CSV analysis using Plotly visualizations and interpretation blocks.",
            "eyebrow": "EV Analysis",
            "hide_header": True,
            "stats": [
                {"title": "EV stations in Istanbul", "value": "2,933", "accent": "teal"},
                {"title": "Total charging sockets", "value": "8,877", "accent": "blue"},
                {"title": "Average sockets per station", "value": "3", "accent": "emerald"},
                {"title": "Active public stations", "value": "2,029", "accent": "teal"},
                {"title": "Active private stations", "value": "904", "accent": "blue"},
                {"title": "Active operators", "value": "133", "accent": "emerald"},
            ],
            "sections": [
                {
                    "title": "EV Adoption in Turkey",
                    "eyebrow": "Section 01",
                    "description": "",
                    "visualizations": [
                        {
                            "chart_title": "Electric Vehicles in Turkey Over Time",
                            "chart_subtitle": "Yearly growth of registered electric vehicles in Turkey.",
                            "mode": "line",
                            "kind": "ev_growth_turkey",
                            "data_file": "data/turkey_vehicles_fuel_type.csv",
                            "description_title": "Electric Vehicles in Turkey Over Time",
                            "description_body": "The chart shows that the number of electric vehicles in Turkey began to rise noticeably after 2021. Since then, growth has accelerated sharply, especially in the past few years. This pattern suggests that electric vehicles are becoming much more common, which also means the need for charging infrastructure will continue to increase.",
                            "source_name": "Istanbul Metropolitan Municipality",
                            "source_url": "https://data.ibb.gov.tr/",
                        },
                        {
                            "chart_title": "Electric Vehicle Share of Total Vehicles (%)",
                            "chart_subtitle": "Yearly share of electric vehicles within the total registered vehicle fleet.",
                            "mode": "line",
                            "kind": "ev_share_turkey",
                            "data_file": "data/turkey_vehicles_fuel_type.csv",
                            "description_title": "Electric Vehicle Share of Total Vehicles (%)",
                            "description_body": "The chart shows that electric vehicles still represent a very small share of the total vehicle fleet in Turkey, but that share has started to grow rapidly in recent years. Until around 2020, the EV share was almost negligible. After that point, the upward trend becomes much steeper. Even though EVs still account for a limited portion of all vehicles, the pace of growth indicates that their share is likely to keep increasing.",
                            "source_name": "Istanbul Metropolitan Municipality",
                            "source_url": "https://data.ibb.gov.tr/",
                        },
                    ],
                },
                {
                    "title": "Istanbul EV Infrastructure",
                    "eyebrow": "Section 02",
                    "description": "",
                    "visualizations": [
                        {
                            "chart_title": "Locations of EV Charging Stations by Charging Type (AC vs DC)",
                            "chart_subtitle": "Map view of station locations classified by available charging type.",
                            "mode": "map",
                            "kind": "station_type_map",
                            "stations_file": "data/ev_stations.csv",
                            "merged_file": "data/ev_stations_sockets_merged.csv",
                            "full_width": True,
                        },
                        {
                            "chart_title": "Top 10 Brands by Number of Stations in Istanbul",
                            "chart_subtitle": "Brand-level distribution of charging stations across Istanbul.",
                            "mode": "bar",
                            "kind": "top_brands_istanbul",
                            "data_file": "data/ev_stations.csv",
                            "description_title": "Top 10 Companies by Number of Stations in Istanbul",
                            "description_body": "The chart shows that Istanbul’s EV charging network is led by a small group of major brands. ZES and VOLTRUN have the largest station networks, each operating more than 270 locations, which places them clearly ahead of the rest. Overall, the distribution suggests that the market is concentrated in the hands of a few leading providers, while several other companies contribute to the wider network.",
                            "source_name": "Istanbul Metropolitan Municipality",
                            "source_url": "https://data.ibb.gov.tr/",
                        },
                        {
                            "chart_title": "EV Charging Sockets by Current Type",
                            "chart_subtitle": "Share of sockets by AC and DC current type.",
                            "mode": "pie",
                            "kind": "socket_current_type_pie",
                            "data_file": "data/ev_sockets.csv",
                            "description_title": "EV Charging Sockets by Current Type",
                            "description_body": "The chart shows that most charging sockets are AC type, making up roughly 70% of the total infrastructure, while DC fast chargers account for about 30%. This indicates that the current network is still primarily based on standard AC charging, with a smaller but still significant share of faster DC charging options.",
                            "source_name": "Istanbul Metropolitan Municipality",
                            "source_url": "https://data.ibb.gov.tr/",
                        },
                        {
                            "chart_title": "Charging Power (kW) Distribution by Current Type",
                            "chart_subtitle": "Distribution of charging power levels across AC and DC sockets.",
                            "mode": "box",
                            "kind": "power_by_current_box",
                            "data_file": "data/ev_sockets.csv",
                            "description_title": "Charging Power Distribution by Current Type",
                            "description_body": "The chart compares charging power levels for AC and DC sockets. DC chargers generally operate at much higher power levels, with most values clustered between roughly 50 kW and 180 kW and some fast chargers reaching even higher. AC chargers, by contrast, tend to operate at much lower power levels, mostly below 25 kW.",
                            "source_name": "Istanbul Metropolitan Municipality",
                            "source_url": "https://data.ibb.gov.tr/",
                        },
                    ],
                },
            ],
        },
        "traffic": {
            "title": "Traffic Data Analysis",
            "hide_header": True,
            "sections": [
                {
                    "title": "Istanbul Traffic Analysis 2023-2025",
                    "eyebrow": "Section 01",
                    "description": "",
                    "visualizations": [
                        {
                            "chart_title": "Average Traffic Volume per Sensor by Hour of Day",
                            "chart_subtitle": "Hourly average traffic intensity across sensor readings.",
                            "mode": "line",
                            "kind": "traffic_hourly_volume",
                            "data_file": "data/traffic_hourly_summary.csv",
                            "description_title": "Average Number of Vehicles Observed per Traffic Sensor by Hour of Day",
                            "description_body": "The chart shows how traffic activity changes over the course of the day based on the average number of vehicles detected by traffic sensors. Traffic is at its lowest during the early morning hours, especially between 2:00 AM and 4:00 AM. Vehicle activity rises sharply from around 6:00 AM as the morning commute begins and reaches one of its peak levels around 7:00 AM. Traffic then remains relatively steady throughout the daytime before increasing again in the late afternoon.",
                            "source_name": "TÜİK",
                            "source_url": "https://veriportali.tuik.gov.tr/en",
                        },
                        {
                            "chart_title": "Average Number of Vehicles Observed per Sensor in 1 Hour Interval",
                            "chart_subtitle": "Weekday comparison of average traffic counts per sensor reading.",
                            "mode": "bar",
                            "kind": "traffic_weekday_volume",
                            "data_file": "data/traffic_weekday_summary.csv",
                            "description_title": "Average Vehicles Observed per Traffic Sensor Reading by Day of Week",
                            "description_body": "The chart shows how traffic levels vary across the days of the week based on the average number of vehicles recorded by traffic sensors within a one-hour interval. Traffic remains fairly stable on weekdays, hovering around 100 vehicles per sensor reading. Thursday records the highest average among the weekdays, while Monday through Friday follow a very similar pattern. Traffic begins to decline over the weekend, falling slightly on Saturday and more noticeably on Sunday.",
                            "source_name": "TÜİK",
                            "source_url": "https://veriportali.tuik.gov.tr/en",
                        },
                        {
                            "chart_title": "Total Traffic Volume by Month",
                            "chart_subtitle": "Monthly totals of observed vehicle movements.",
                            "mode": "bar",
                            "kind": "traffic_monthly_volume",
                            "data_file": "data/traffic_monthly_summary.csv",
                            "description_title": "Monthly Total Traffic Volume Based on Sensor Observations",
                            "description_body": "The chart shows the total number of vehicles detected by traffic sensors each month. Traffic volume fluctuates through the year but generally rises in 2024 compared with 2023. Some of the highest traffic levels appear in the middle and later months of 2024, suggesting periods of increased mobility or seasonal activity. The month-to-month variation indicates that traffic demand is not constant and may be shaped by seasonality, holidays, or broader economic conditions.",
                            "source_name": "TÜİK",
                            "source_url": "https://veriportali.tuik.gov.tr/en",
                        },
                    ],
                },
                {
                    "title": "Vehicle Traffic Density Across Istanbul 2023-2025",
                    "eyebrow": "Section 02",
                    "description": "",
                    "visualizations": [
                        {
                            "chart_title": "Vehicle Traffic Density Across Istanbul",
                            "chart_subtitle": "Map of sensor locations scaled by observed traffic volume.",
                            "mode": "map",
                            "kind": "traffic_hotspots_map",
                            "data_file": "data/traffic_location_summary.csv",
                            "full_width": True,
                        },
                    ],
                },
            ],
        },
    },
    "tr": {
        "about": {
            "title": "Hakkında",
            "eyebrow": "Proje Özeti",
            "overview": {
                "title": "Elektrikli Araç Şarj İstasyonu Yer Seçimi için Karar Destek Modeli",
                "body": "Bu gösterge paneli, elektrikli araç şarj istasyonlarının yer seçimine yönelik bir karar destek modeli için veri analizi sunmaktadır. Projenin amacı, mevcut elektrikli araç şarj altyapısının yüksek araç hareketliliğinin görüldüğü alanlarla ne ölçüde örtüştüğünü değerlendirmektir. Trafik sensörü verileri ile şarj istasyonlarına ve araç eğilimlerine ilişkin bilgiler bir araya getirilerek, gelecekte ihtiyaç duyulabilecek şarj altyapısının nerelere yönlendirilmesi gerektiğine dair daha bilinçli kararları destekleyecek örüntüler ve içgörüler ortaya konmaktadır.",
            },
            "data_description": {
                "title": "Veri Setlerinin Tanımı",
                "description": "Bu gösterge paneli, elektrikli araç altyapısını ve trafik talebi örüntülerini incelemek için kamuya açık birden fazla veri setini bir araya getirmektedir.",
                "sources": [
                    {
                        "title": "Elektrikli Araç Altyapı Verisi",
                        "source": "İstanbul Büyükşehir Belediyesi",
                        "url": "https://data.ibb.gov.tr/",
                        "description": "Bu veri seti; şarj istasyonu konumları, işletmeciler, markalar, soket türleri ve güç seviyeleri dahil olmak üzere elektrikli araç şarj altyapısına ilişkin ayrıntılı bilgiler içermektedir. Coğrafi koordinatlar, şarj istasyonlarının mekânsal dağılımını görselleştirmek için kullanılmaktadır.",
                    },
                    {
                        "title": "Trafik Sensör Verisi",
                        "source": "TÜİK",
                        "url": "https://veriportali.tuik.gov.tr/",
                        "description": "Bu veri seti, sabit trafik sensörlerinden toplanmış 36 milyon trafik kaydını içermektedir. Her gözlemde tespit edilen araç sayısı, trafik hızı istatistikleri ile ilgili konum ve zaman bilgileri yer almaktadır. Bu ölçümler, farklı bölgeler ve zaman dilimlerindeki trafik yoğunluğunu anlamaya yardımcı olmaktadır.",
                    },
                    {
                        "title": "Tescilli Araç İstatistikleri",
                        "source": "İstanbul Büyükşehir Belediyesi",
                        "url": "https://data.ibb.gov.tr/",
                        "description": "Bu veri seti, Türkiye’de yakıt türüne göre kayıtlı araçlara ilişkin yıllık istatistikleri sunmaktadır. Benzinli, dizel, LPG’li, hibrit ve elektrikli araçlara ait veriler, elektrikli araçların zaman içindeki büyümesini göstermekte ve şarj altyapısının giderek artan önemine bağlam kazandırmaktadır.",
                    },
                ],
            },
            "team": {
                "title": "Ekip Üyeleri",
                "description": "",
                "members": [
                    {"name": "Itır Berber", "role": "Öğrenci"},
                    {"name": "Eslem Türkoğlu", "role": "Öğrenci"},
                    {"name": "Mustafa Talha Kaynar", "role": "Öğrenci"},
                    {"name": "Peyman Khodabandehlouei", "role": "Öğrenci"},
                ],
                "professors": [
                    {"name": "Doç. Dr. Adnan Çorum", "role": "Danışman"},
                    {"name": "Dr. Öğr. Üyesi Betül Erdoğdu", "role": "Danışman"},
                ],
            },
        },
        "ev_adoption": {
            "title": "Elektrikli Araç Veri Analizi",
            "subtitle": "Elektrikli araç verilerine dayalı CSV analizleri için Plotly görselleştirmeleri ve yorum alanları hazırlandı.",
            "eyebrow": "Elektrikli Araç Analizi",
            "hide_header": True,
            "stats": [
                {"title": "İstanbul’daki EA istasyon sayısı", "value": "2,933", "accent": "teal"},
                {"title": "Toplam şarj soketi", "value": "8,877", "accent": "blue"},
                {"title": "İstasyon başına ortalama soket", "value": "3", "accent": "emerald"},
                {"title": "Aktif kamuya açık istasyon", "value": "2,029", "accent": "teal"},
                {"title": "Aktif özel istasyon", "value": "904", "accent": "blue"},
                {"title": "Aktif operatör", "value": "133", "accent": "emerald"},
            ],
            "sections": [
                {
                    "title": "Türkiye’de Elektrikli Araç Yayılımı",
                    "eyebrow": "Bölüm 01",
                    "description": "",
                    "visualizations": [
                        {
                            "chart_title": "Türkiye’de Elektrikli Araçların Yıllara Göre Gelişimi",
                            "chart_subtitle": "Türkiye’de kayıtlı elektrikli araç sayısının yıllık değişimi.",
                            "mode": "line",
                            "kind": "ev_growth_turkey",
                            "data_file": "data/turkey_vehicles_fuel_type.csv",
                            "description_title": "Türkiye’de Elektrikli Araçların Yıllara Göre Gelişimi",
                            "description_body": "Grafik, Türkiye’de elektrikli araç sayısının özellikle 2021 sonrasında belirgin biçimde artmaya başladığını göstermektedir. Son birkaç yılda bu artış çok daha hızlanmıştır. Bu eğilim, elektrikli araçların giderek yaygınlaştığını ve buna paralel olarak şarj altyapısına duyulan ihtiyacın da artacağını göstermektedir.",
                            "source_name": "İstanbul Büyükşehir Belediyesi",
                            "source_url": "https://data.ibb.gov.tr/",
                        },
                        {
                            "chart_title": "Elektrikli Araçların Toplam Araçlar İçindeki Payı (%)",
                            "chart_subtitle": "Elektrikli araçların toplam kayıtlı araç parkı içindeki yıllık payı.",
                            "mode": "line",
                            "kind": "ev_share_turkey",
                            "data_file": "data/turkey_vehicles_fuel_type.csv",
                            "description_title": "Elektrikli Araçların Toplam Araçlar İçindeki Payı (%)",
                            "description_body": "Grafik, elektrikli araçların Türkiye’deki toplam araç parkı içindeki payının hâlâ düşük olduğunu; ancak son yıllarda hızlı biçimde yükselmeye başladığını göstermektedir. 2020’ye kadar bu oran neredeyse ihmal edilebilir düzeydeyken, sonrasında artış eğrisi belirgin biçimde dikleşmektedir. Elektrikli araçların toplam içindeki payı bugün sınırlı olsa da, artış hızının önümüzdeki dönemde de süreceği anlaşılmaktadır.",
                            "source_name": "İstanbul Büyükşehir Belediyesi",
                            "source_url": "https://data.ibb.gov.tr/",
                        },
                    ],
                },
                {
                    "title": "İstanbul’daki Elektrikli Araç Şarj Altyapısı",
                    "eyebrow": "Bölüm 02",
                    "description": "",
                    "visualizations": [
                        {
                            "chart_title": "Şarj Türüne Göre Elektrikli Araç İstasyonlarının Konumları (AC / DC)",
                            "chart_subtitle": "İstasyonların mevcut şarj türüne göre sınıflandırıldığı harita görünümü.",
                            "mode": "map",
                            "kind": "station_type_map",
                            "stations_file": "data/ev_stations.csv",
                            "merged_file": "data/ev_stations_sockets_merged.csv",
                            "full_width": True,
                        },
                        {
                            "chart_title": "İstanbul’da İstasyon Sayısına Göre İlk 10 Marka",
                            "chart_subtitle": "İstanbul genelinde şarj istasyonlarının markalara göre dağılımı.",
                            "mode": "bar",
                            "kind": "top_brands_istanbul",
                            "data_file": "data/ev_stations.csv",
                            "description_title": "İstanbul’da İstasyon Sayısına Göre İlk 10 Şirket",
                            "description_body": "Grafik, İstanbul’daki elektrikli araç şarj ağına birkaç büyük markanın yön verdiğini göstermektedir. ZES ve VOLTRUN, 270’in üzerinde istasyonla diğer sağlayıcılardan belirgin biçimde ayrışmaktadır. Genel dağılım, pazarın birkaç güçlü oyuncu etrafında yoğunlaştığını; buna karşılık daha küçük ölçekte faaliyet gösteren başka şirketlerin de ağı tamamladığını göstermektedir.",
                            "source_name": "İstanbul Büyükşehir Belediyesi",
                            "source_url": "https://data.ibb.gov.tr/",
                        },
                        {
                            "chart_title": "Akım Türüne Göre Elektrikli Araç Şarj Soketleri",
                            "chart_subtitle": "AC ve DC soketlerin toplam içindeki payı.",
                            "mode": "pie",
                            "kind": "socket_current_type_pie",
                            "data_file": "data/ev_sockets.csv",
                            "description_title": "Akım Türüne Göre Elektrikli Araç Şarj Soketleri",
                            "description_body": "Grafik, şarj soketlerinin büyük bölümünün AC tipinde olduğunu ve toplam altyapının yaklaşık %70’ini oluşturduğunu göstermektedir. DC hızlı şarj soketleri ise yaklaşık %30 paya sahiptir. Bu durum, mevcut şebekenin ağırlıklı olarak standart AC şarj altyapısına dayandığını; ancak daha hızlı DC şarj seçeneklerinin de önemli bir yer tuttuğunu göstermektedir.",
                            "source_name": "İstanbul Büyükşehir Belediyesi",
                            "source_url": "https://data.ibb.gov.tr/",
                        },
                        {
                            "chart_title": "Akım Türüne Göre Şarj Gücü (kW) Dağılımı",
                            "chart_subtitle": "AC ve DC soketlerdeki şarj gücü seviyelerinin dağılımı.",
                            "mode": "box",
                            "kind": "power_by_current_box",
                            "data_file": "data/ev_sockets.csv",
                            "description_title": "Akım Türüne Göre Şarj Gücü Dağılımı",
                            "description_body": "Grafik, AC ve DC soketlerdeki şarj gücü seviyelerini karşılaştırmaktadır. DC şarj üniteleri genellikle çok daha yüksek güç seviyelerinde çalışmakta; değerlerin önemli bölümü yaklaşık 50 kW ile 180 kW arasında toplanmakta ve bazı hızlı şarj üniteleri bunun da üzerine çıkmaktadır. AC şarj üniteleri ise çoğunlukla 25 kW’ın altındaki daha düşük güç seviyelerinde yer almaktadır.",
                            "source_name": "İstanbul Büyükşehir Belediyesi",
                            "source_url": "https://data.ibb.gov.tr/",
                        },
                    ],
                },
            ],
        },
        "traffic": {
            "title": "Trafik Veri Analizi",
            "hide_header": True,
            "sections": [
                {
                    "title": "İstanbul Trafik Analizi 2023-2025",
                    "eyebrow": "Bölüm 01",
                    "description": "",
                    "visualizations": [
                        {
                            "chart_title": "Günün Saatlerine Göre Sensör Başına Ortalama Trafik Hacmi",
                            "chart_subtitle": "Sensör okumalarına göre saatlik ortalama trafik yoğunluğu.",
                            "mode": "line",
                            "kind": "traffic_hourly_volume",
                            "data_file": "data/traffic_hourly_summary.csv",
                            "description_title": "Günün Saatlerine Göre Trafik Sensörü Başına Ortalama Araç Sayısı",
                            "description_body": "Grafik, trafik sensörleri tarafından tespit edilen ortalama araç sayısına göre gün içindeki trafik hareketliliğinin nasıl değiştiğini göstermektedir. Trafik düzeyi özellikle gece 02.00 ile 04.00 saatleri arasında en düşük seviyededir. Sabah işe gidiş saatlerinin başlamasıyla birlikte 06.00 civarında trafik hızla artmakta ve 07.00 civarında günün en yüksek seviyelerinden birine ulaşmaktadır. Gün içinde trafik görece dengeli seyrederken, akşamüstü saatlerinde yeniden artış görülmektedir.",
                            "source_name": "TÜİK",
                            "source_url": "https://veriportali.tuik.gov.tr/",
                        },
                        {
                            "chart_title": "1 Saatlik Aralıkta Sensör Başına Gözlenen Ortalama Araç Sayısı",
                            "chart_subtitle": "Haftanın günlerine göre ortalama trafik sayılarının karşılaştırılması.",
                            "mode": "bar",
                            "kind": "traffic_weekday_volume",
                            "data_file": "data/traffic_weekday_summary.csv",
                            "description_title": "Haftanın Günlerine Göre Trafik Sensörü Okuması Başına Ortalama Araç Sayısı",
                            "description_body": "Grafik, bir saatlik zaman aralığında trafik sensörleri tarafından kaydedilen ortalama araç sayısına göre trafik düzeylerinin haftanın günlerine göre nasıl değiştiğini göstermektedir. Hafta içi trafik değerleri birbirine oldukça yakın seyretmekte ve sensör okuması başına yaklaşık 100 araç düzeyinde yoğunlaşmaktadır. Perşembe günü hafta içindeki en yüksek ortalamaya sahipken, Pazartesi’den Cuma’ya kadar genel desen oldukça benzerdir. Hafta sonuna doğru trafik azalmaya başlamakta; Cumartesi günü sınırlı, Pazar günü ise daha belirgin bir düşüş görülmektedir.",
                            "source_name": "TÜİK",
                            "source_url": "https://veriportali.tuik.gov.tr/",
                        },
                        {
                            "chart_title": "Aylara Göre Toplam Trafik Hacmi",
                            "chart_subtitle": "Gözlenen toplam araç hareketliliğinin aylık dağılımı.",
                            "mode": "bar",
                            "kind": "traffic_monthly_volume",
                            "data_file": "data/traffic_monthly_summary.csv",
                            "description_title": "Sensör Gözlemlerine Dayalı Aylık Toplam Trafik Hacmi",
                            "description_body": "Grafik, trafik sensörleri tarafından aylık bazda tespit edilen toplam araç sayısını göstermektedir. Trafik hacmi yıl boyunca dalgalanmakla birlikte, 2024 yılında 2023’e kıyasla genel olarak daha yüksek bir seviyeye çıkmaktadır. En yüksek trafik değerlerinin bir kısmı 2024’ün orta ve son dönemlerinde görülmekte; bu durum artan hareketlilik ya da mevsimsel etkilerle ilişkilendirilebilmektedir. Aylar arasındaki değişim, trafik talebinin sabit olmadığını ve mevsimsellik, tatil dönemleri veya ekonomik koşullar gibi etkenlerden etkilenebileceğini göstermektedir.",
                            "source_name": "TÜİK",
                            "source_url": "https://veriportali.tuik.gov.tr/",
                        },
                    ],
                },
                {
                    "title": "İstanbul Genelinde Araç Trafiği Yoğunluğu 2023-2025",
                    "eyebrow": "Bölüm 02",
                    "description": "",
                    "visualizations": [
                        {
                            "chart_title": "İstanbul Genelinde Araç Trafiği Yoğunluğu",
                            "chart_subtitle": "Sensör konumlarının gözlenen trafik hacmine göre ölçeklendirildiği harita.",
                            "mode": "map",
                            "kind": "traffic_hotspots_map",
                            "data_file": "data/traffic_location_summary.csv",
                            "full_width": True,
                        },
                    ],
                },
            ],
        },
    },
}


def get_page_content(page_key: str) -> dict:
    """Return page content for the active language, falling back to English."""
    language = get_language()
    localized_pages = PAGE_CONTENT.get(language, PAGE_CONTENT["en"])
    return localized_pages.get(page_key, PAGE_CONTENT["en"][page_key])
