class Vehicle:
    def __init__(self, brand, model):
        # PERBAIKAN UNTUK POIN 4: VALIDASI TEKS
        '''BRAND DAN MODEL TIDAK BOLEH BERUPA STRING ATAU KOSONG'''
        if type(brand) is not str or not brand.strip(): 
            raise ValueError("Brand tidak boleh kosong dan harus berupa teks!")
        if type(model) is not str or not model.strip():
            raise ValueError("Model tidak boleh kosong dan harus berupa teks!")
        
        self.brand = brand
        self.model = model

    def drive(self):
        print(f"The {self.brand} {self.model} is driving.")


class Car(Vehicle):
    def __init__(self, brand, model, doors):
        super().__init__(brand, model)
        # PERBAIKAN UNTUK POIN 3: VALIDASI ATRIBUT
        '''PINTU HARUS ANGKA BULAT (INTEGER) DAN LEBIH DARI 0'''
        if type(doors) is not int or doors <= 0:
            raise ValueError("Jumlah pintu harus angka bulat positif!")
        
        self.doors = doors

    def honk(self):
        print("Beep! Beep!")


class Truck(Vehicle):
    def __init__(self, brand, model, load_capacity):
        super().__init__(brand, model)
        # PERBAIKAN UNTUK POIN 3: VALIDASI ATRIBUT
        '''KAPASITAS MUATAN ADALAH ANGKA DAN LEBIH DARI 0'''
        if type(load_capacity) not in [int, float] or load_capacity <= 0:
            raise ValueError("Kapasitas muatan harus angka positif!")
        
        self.load_capacity = load_capacity

    def load(self, weight):
        # PERBAIKAN UNTUK POIN 2: CEK TIPE DATA
        '''INPUT UNTUK BERAT (WEIGHT) HARUS ANGKA POSITIF'''
        if type(weight) not in [int, float] or weight <= 0:
            raise ValueError("Berat muatan harus angka positif!")
        
        # PERBAIKAN UNTUK POIN 1: CEK KAPASITAS
        '''MENCEGAH LOGIKA KELEBIHAN MUATAN'''
        if weight > self.load_capacity:
            raise ValueError(f"Kapasitas muatan berlebih! Maksimal hanya {self.load_capacity} kg.")
        
        print(f"Loaded {weight} kg.")


def main():
    print("--- Memulai Simulasi Kendaraan ---")
    
    # PERBAIKAN UNTUK POIN 5: TOP-LEVEL HANDLING
    '''EKSEKUSI DENGAN TRY-EXCEPT UNTUK MENCEGAH CRASH PROGRAM'''
    try:
        # Inisialisasi Objek
        my_car = Car("Toyota", "Corolla", 4)
        my_truck = Truck("Ford", "F-150", 1000)

        # Pemanggilan Metode yang Valid
        my_car.drive()
        my_car.honk()
        my_truck.drive()
        
        # Memicu ValueError karena 1200 > 1000
        print("Memuat 1200 kg ke dalam truk...")
        my_truck.load(1200) 

    except ValueError as e:
        print(f"ERROR: {e}")
        
    print("--- Simulasi Kendaraan Selesai ---")


if __name__ == "__main__":
    main()