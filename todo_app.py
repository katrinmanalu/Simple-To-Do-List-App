# author: Katrin
# simple terminal-based to-do list app

import os

TODO_FILE = "todo.txt"

def load_tasks():
    if not os.path.exists(TODO_FILE):
        return []
    with open(TODO_FILE, "r") as f:
        return [line.strip() for line in f.readlines()]

def save_tasks(tasks):
    with open(TODO_FILE, "w") as f:
        for task in tasks:
            f.write(task + "\n")

def show_tasks(tasks):
    if not tasks:
        print("Belum ada tugas.")
    else:
        print("\nDaftar Tugas:")
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task}")
    print()

def add_task(tasks):
    new_task = input("Masukkan tugas baru: ")
    tasks.append(new_task)
    save_tasks(tasks)
    print(f"Tugas '{new_task}' berhasil ditambahkan!\n")

def delete_task(tasks):
    show_tasks(tasks)
    if not tasks:
        return
    try:
        num = int(input("Masukkan nomor tugas yang ingin dihapus: "))
        if 1 <= num <= len(tasks):
            removed = tasks.pop(num - 1)
            save_tasks(tasks)
            print(f"Tugas '{removed}' berhasil dihapus!\n")
        else:
            print("Nomor tidak valid.\n")
    except ValueError:
        print("Input harus berupa angka.\n")

def main():
    tasks = load_tasks()
    while True:
        print("=== TO-DO LIST APP ===")
        print("1. Lihat tugas")
        print("2. Tambah tugas")
        print("3. Hapus tugas")
        print("4. Keluar")
        choice = input("Pilih menu (1-4): ")

        if choice == "1":
            show_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            delete_task(tasks)
        elif choice == "4":
            print("Keluar dari aplikasi. Sampai jumpa!")
            break
        else:
            print("Pilihan tidak valid.\n")

if __name__ == "__main__":
    main()
