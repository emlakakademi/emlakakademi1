import os
from zipfile import ZipFile

project_name = "EmlakAkademi"
base_dir = f"./{project_name}"
os.makedirs(base_dir, exist_ok=True)

# HTML ve CSS içeriği
files = {
    "index.html": """<!DOCTYPE html>
<html lang="tr">
<head>
    <meta charset="UTF-8">
    <title>EmlakAkademi - Emlak Eğitim Platformu</title>
    <link rel="stylesheet" href="style.css">
</head>
<body>
    <header>
        <div class="container">
            <h1>EmlakAkademi</h1>
            <nav>
                <ul>
                    <li><a href="index.html">Anasayfa</a></li>
                    <li><a href="#">Dersler</a></li>
                    <li><a href="#">Hakkımızda</a></li>
                    <li><a href="#">İletişim</a></li>
                    <li><a href="giris.html">Giriş</a></li>
                    <li><a href="uye-ol.html" class="signup">Üye Ol</a></li>
                </ul>
            </nav>
        </div>
    </header>
    <section class="hero">
        <div class="container">
            <h2>2019'dan Beri Güvenilir Emlak Eğitimi</h2>
            <p>Emlak alım-satımı hakkında bilgi sahibi olun, yatırımlarınızı güvenle yapın.</p>
            <a href="#" class="btn">Eğitimlere Göz At</a>
        </div>
    </section>
    <footer>
        <div class="container">
            <p>© 2019 - 2025 EmlakAkademi. Tüm hakları saklıdır.</p>
        </div>
    </footer>
</body>
</html>
""",
    "style.css": """body {
    margin: 0;
    font-family: 'Segoe UI', sans-serif;
    background-color: #ecf0f1;
    color: #2c3e50;
}
.container {
    width: 90%;
    max-width: 1200px;
    margin: auto;
}
header {
    background-color: #2c3e50;
    padding: 20px 0;
    color: white;
}
nav ul {
    list-style: none;
    float: right;
    margin: 0;
    padding: 0;
}
nav ul li {
    display: inline-block;
    margin-left: 20px;
}
nav ul li a {
    color: white;
    text-decoration: none;
}
.signup {
    background: #27ae60;
    padding: 5px 10px;
    border-radius: 5px;
}
.hero {
    background: #27ae60;
    color: white;
    padding: 60px 20px;
    text-align: center;
}
.hero .btn {
    background: white;
    color: #27ae60;
    padding: 10px 20px;
    text-decoration: none;
    border-radius: 5px;
    font-weight: bold;
}
footer {
    background: #2c3e50;
    color: white;
    text-align: center;
    padding: 20px 0;
}""",
    "giris.html": """<!DOCTYPE html>
<html lang="tr">
<head>
    <meta charset="UTF-8">
    <title>Giriş Yap - EmlakAkademi</title>
    <link rel="stylesheet" href="style.css">
</head>
<body>
    <div class="container">
        <h2>Giriş Yap</h2>
        <form>
            <label for="email">E-posta:</label><br>
            <input type="email" id="email" name="email"><br><br>
            <label for="password">Şifre:</label><br>
            <input type="password" id="password" name="password"><br><br>
            <button type="submit">Giriş Yap</button>
        </form>
    </div>
</body>
</html>
""",
    "uye-ol.html": """<!DOCTYPE html>
<html lang="tr">
<head>
    <meta charset="UTF-8">
    <title>Üye Ol - EmlakAkademi</title>
    <link rel="stylesheet" href="style.css">
</head>
<body>
    <div class="container">
        <h2>Üye Ol</h2>
        <form>
            <label for="name">Ad Soyad:</label><br>
            <input type="text" id="name" name="name"><br><br>
            <label for="email">E-posta:</label><br>
            <input type="email" id="email" name="email"><br><br>
            <label for="password">Şifre:</label><br>
            <input type="password" id="password" name="password"><br><br>
            <button type="submit">Kayıt Ol</button>
        </form>
    </div>
</body>
</html>
"""
}

# Dosyaları yaz
for filename, content in files.items():
    with open(os.path.join(base_dir, filename), "w", encoding="utf-8") as f:
        f.write(content)

# Zip dosyası oluştur
zip_path = f"{project_name}.zip"
with ZipFile(zip_path, 'w') as zipf:
    for file in files:
        zipf.write(os.path.join(base_dir, file), arcname=file)

print(f"{zip_path} başarıyla oluşturuldu.")
