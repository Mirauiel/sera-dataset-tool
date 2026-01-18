import json
import os
import sys

FILE_NAME = "sera_dataset.json"
TARGET = 1000

def clear_screen():
    os.system('clear')

def load_data():
    if not os.path.exists(FILE_NAME):
        return []
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as f:
            return json.load(f)
    except:
        return []

def save_data(data):
    with open(FILE_NAME, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

def print_status(count):
    bar_length = 30
    filled_length = int(bar_length * count // TARGET)
    bar = '█' * filled_length + '-' * (bar_length - filled_length)
    print(f"\n==================================================")
    print(f"   SERA AI DATASET TOOL (v0.1) - @utkukalender")
    print(f"==================================================")
    print(f"İlerleme: [{bar}] {count}/{TARGET}")
    print(f"Komutlar: 'exit' -> Çıkış | 'undo' -> Sonuncuyu Sil")
    print(f"==================================================\n")

def main():
    dataset = load_data()
    
    while True:
        clear_screen()
        print_status(len(dataset))
        
        try:
            instruction = input("\033[94m[Instruction]\033[0m (Kullanıcı ne diyor?): ").strip()
            
            if instruction.lower() == 'exit':
                print("\nKaydedildi ve çıkılıyor. Görüşürüz!")
                sys.exit()
            
            if instruction.lower() == 'undo':
                if dataset:
                    removed = dataset.pop()
                    save_data(dataset)
                    print(f"\n\033[91mSilindi:\033[0m {removed['instruction']}")
                    input("Devam etmek için Enter'a bas...")
                else:
                    print("\nSilinecek veri yok!")
                    input("Devam...")
                continue

            if not instruction: continue

            inp = input("\033[94m[Input]\033[0m (Ek bağlam? Enter ile geç): ").strip()

            output = input("\033[92m[Output]\033[0m (Sera ne cevap verecek?): ").strip()
            
            if not output:
                print("\n\033[91mHata:\033[0m Output boş olamaz!")
                input("Tekrar denemek için Enter...")
                continue

            entry = {
                "instruction": instruction,
                "input": inp,
                "output": output
            }

            dataset.append(entry)
            save_data(dataset)
            
        except KeyboardInterrupt:
            print("\nÇıkış yapılıyor...")
            sys.exit()

if __name__ == "__main__":
    main()
