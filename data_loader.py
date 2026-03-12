import fastf1
import pandas as pd
import os

cache_dir = 'f1_cache'
os.makedirs(cache_dir, exist_ok=True)
fastf1.Cache.enable_cache(cache_dir)

def get_season_results(year):
    print(f"\n--- {year} Sezonu Verileri Çekiliyor ---")
    schedule = fastf1.get_event_schedule(year) 
    
    all_results = []
    
    for index, event in schedule.iterrows():
        if event['EventFormat'] == 'testing':
            continue
            
        print(f"⏳ {event['EventName']} aranıyor...")
        try:
            session = fastf1.get_session(year, event['RoundNumber'], 'R')
            session.load(telemetry=False, laps=False, weather=False) 
            
            results = session.results
            
            # Verinin gerçekten gelip gelmediğini kontrol ediyoruz
            if results is not None and not results.empty:
                results['Year'] = year
                results['RaceName'] = event['EventName']
                results['RoundNumber'] = event['RoundNumber']
                
                all_results.append(results)
                print(f"   ✅ Başarılı!")
            else:
                print(f"   ⚠️ Sonuçlar boş döndü.")
                
        except Exception as e:
            # Artık hatanın ne olduğunu tam olarak göreceğiz
            print(f"   ❌ HATA: {e}")
            
    if all_results:
        return pd.concat(all_results, ignore_index=True)
    return pd.DataFrame()

# TEST İÇİN ÖNCE SADECE 2023 YILINI ÇEKELİM
years_to_fetch = [2023]
final_data = pd.DataFrame()

for y in years_to_fetch:
    season_df = get_season_results(y)
    
    # concat işleminde empty dataframe uyarılarını engellemek için kontrol
    if not season_df.empty: 
        if final_data.empty:
            final_data = season_df
        else:
            final_data = pd.concat([final_data, season_df], ignore_index=True)

csv_filename = 'f1_data_raw.csv'
final_data.to_csv(csv_filename, index=False)

print(f"\n🏆 İşlem Tamamlandı!")
print(f"Toplam Satır Sayısı: {len(final_data)}")
print(f"Veriler '{csv_filename}' dosyasına kaydedildi.")