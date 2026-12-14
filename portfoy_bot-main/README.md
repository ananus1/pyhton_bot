# 🚀 Portföy Botu | Discord Project Manager

![Python](https://img.shields.io/badge/Python-3-blue?logo=python&logoColor=white)
![Discord](https://img.shields.io/badge/Discord-discord.py-5865F2?logo=discord&logoColor=white)
![SQLite](https://img.shields.io/badge/Database-SQLite-003B57?logo=sqlite&logoColor=white)

Kodland Python kursu kapsamında geliştirilen bu Discord botu, yazılım projelerini tek bir portföyde saklamayı ve yönetmeyi sağlar. Kullanıcılar projelerini ekleyebilir, durumlarını güncelleyebilir, kullandıkları teknolojileri kaydedebilir ve ilerlemelerini takip edebilir. Veriler SQLite veri tabanında Discord kullanıcı kimliğine göre saklanır.

## ✨ Özellikler

- **Proje yönetimi:** Proje ekleme, listeleme, düzenleme ve silme.
- **Beceri etiketleri:** Python, SQL, API ve Discord.
- **Durum takibi:** Prototip oluşturma, geliştirme, tamamlanma, güncelleme ve bırakılma.
- **Proje ayrıntıları:** Açıklama, bağlantı, durum ve becerileri bir kartta gösterme.
- **Portföy istatistikleri:** Toplam proje sayısı ve tamamlanma oranı.

## 💬 Bot komutları

| Komut | Açıklama |
|---|---|
| `!start` | Karşılama mesajı |
| `!info` | Renkli komut rehberi |
| `!new_project` | Yeni proje ekleme |
| `!projects` | Kendi projelerini listeleme |
| `!update_projects` | Proje bilgilerini güncelleme |
| `!skills` | Projeye beceri ekleme |
| `!delete` | Proje silme |
| `!detail Proje Adı` | Belirli bir projenin ayrıntılarını gösterme |
| `!stats` | Portföy istatistiklerini gösterme |

### Örnek portföy özeti

Aşağıdaki değerler örnektir; gerçek sonuçlar veri tabanına göre değişir.

```text
!stats

Portföy Özeti
Toplam proje: 4
Tamamlanan: 3
Tamamlanma oranı: %75.0
```

## 🛠️ Kurulum

Python 3.8 veya daha yeni, discord.py ile uyumlu bir Python sürümü ve Discord bot hesabı gerekir.

```powershell
git clone https://github.com/ananus1/pyhton_bot.git
cd pyhton_bot/portfoy_bot-main
python -m pip install -r requirements.txt
```

[Discord Developer Portal](https://discord.com/developers/applications) üzerinden bot oluştur. Bot ayarlarında **Message Content Intent** seçeneğini etkinleştir ve botu mesaj gönderme ve Embed Links izinleriyle sunucuna ekle.

Windows PowerShell oturumunda kendi tokenini tanımla:

```powershell
$env:DISCORD_TOKEN = "KENDI_BOT_TOKENIN"
python bot.py
```

Bot başlatıldığında gerekli veri tabanı tabloları otomatik hazırlanır. Bot tokenini GitHub'a yükleme veya başkalarıyla paylaşma.

## 📁 Proje yapısı

```text
portfoy_bot-main/
├── bot.py            # Discord komutları
├── logic.py          # SQLite veri tabanı işlemleri
├── config.py         # Ortam değişkeninden token okuma
├── requirements.txt  # Python bağımlılıkları
├── .gitignore        # Yerel ve gizli dosyaların korunması
└── README.md         # Proje dokümantasyonu
```

Veri tabanında `projects`, `skills`, `project_skills` ve `status` tabloları bulunur.

## 🆕 Bu sürümde yapılan değişiklikler

- `!stats` komutu ile tamamlanma yüzdesi hesaplanıyor.
- `!detail` komutu ile proje bilgileri ve beceriler gösteriliyor.
- Yardım menüsü Discord Embed kullanılarak düzenlendi.
- Proje durumunun güncellenmesindeki hata düzeltildi.
- Komut yanıtları için 60 saniyelik zaman aşımı eklendi.
- Aynı becerinin tekrar eklenmesi önlendi ve kullanıcıların proje becerileri ayrıldı.
- Veri tabanı başlangıcı otomatikleştirildi.
- Bot tokeni ortam değişkenine taşındı.

---

**Geliştirme ortamı:** Python · SQLite · Discord.py | **Proje:** Kodland Portföy Botu
