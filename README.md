# 🏎️ F1 2026 Champion Predictor

[![Python](https://img.shields.io/badge/Python-3.x-blue.svg?style=for-the-badge&logo=python)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=for-the-badge&logo=fastapi)](https://fastapi.tiangolo.com/)
[![React](https://img.shields.io/badge/React-Vite-%2361DAFB.svg?style=for-the-badge&logo=react)](https://reactjs.org/)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-316192?style=for-the-badge&logo=postgresql)](https://www.postgresql.org/)

2026 Formula 1 sezonu şampiyonunu, geçmiş veri analizleri ve makine öğrenmesi (Random Forest/XGBoost) teknikleriyle tahmin etmeyi amaçlayan uçtan uca (End-to-End) bir full-stack web uygulamasıdır.

## 🚀 Proje Hakkında

Bu proje, F1 tarihindeki pilot performanslarını, yarış sonuçlarını ve teknik takım güçlerini analiz ederek gelecekteki şampiyonluk yarışını modellemektedir. Veri madenciliği aşamasında `FastF1` kütüphanesi kullanılmakta, tahmin modeli `Scikit-Learn` ile eğitilmekte ve sonuçlar modern bir `React` arayüzü ile sunulmaktadır.

### ✨ Temel Özellikler
- **Veri Madenciliği:** FastF1 API üzerinden geçmişe dönük detaylı yarış sonuçları ve tur verileri.
- **Veri Ön İşleme:** Pandas ile veri temizleme, eksik veri yönetimi ve özellik mühendisliği (Feature Engineering).
- **Makine Öğrenmesi Tahmini:** Geçmiş sezon verileriyle eğitilmiş sınıflandırma modeli.
- **REST API:** FastAPI ile saniyeler içinde yanıt veren, model tahmini sunan backend.
- **Modern Arayüz:** React ve Tailwind CSS ile hızlı, kullanıcı dostu ekranlar.

## 🛠️ Teknoloji Yığını (Tech Stack)

- **Backend / Makine Öğrenmesi:** Python, FastAPI, Pandas, Scikit-Learn, FastF1
- **Frontend:** React (Vite), Tailwind CSS, Axios
- **Veritabanı (ORM):** PostgreSQL, SQLAlchemy
- **Dağıtım (Deployment):** Railway (Monorepo)

## 📂 Klasör Yapısı (Monorepo)

```text
f1-project/
├── backend/                  # Python (API & ML Modeli)
│   ├── f1_cache/             # FastF1 geçici verileri (Git'ten gizli)
│   ├── data_loader.py        # Veri çekme betiği
│   ├── preprocessing.py      # Veri temizleme ve hazırlama
│   ├── train_model.py        # Modeli eğiten betik
│   ├── main.py               # FastAPI sunucusu
│   └── requirements.txt      # Python bağımlılıkları
├── frontend/                 # React Uygulaması (Vite)
│   ├── src/                  # UI Bileşenleri ve Sayfalar
│   └── package.json          # Node bağımlılıkları
├── .gitignore                # venv, __pycache__, f1_cache gizlemeleri
└── README.md                 # Proje dökümantasyonu
