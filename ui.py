from tkinter import ttk, filedialog, messagebox, simpledialog, Tk, Canvas, StringVar,Label
from PIL import Image, ImageTk
from load_model import predict_breed
from database import select_breed_info, register_dog

root = Tk()
current_img_display = None

def finish():
    root.destroy()
    print("Закрытие приложения")

def start_app():
    global canvas, info_label, root, info_text
    root.geometry("1000x700+200+100")
    root.title("Dog Classifier Pro")

    left_frame = ttk.Frame(root)
    left_frame.pack(side="left", padx=20, pady=20, fill="both", expand=True)

    canvas = Canvas(left_frame, width=500, height=500, bg="#f0f0f0", relief="sunken", borderwidth=2)
    canvas.pack(pady=10)

    btn_select = ttk.Button(left_frame, text="Загрузить фото собаки", command=select_photo)
    btn_select.pack(pady=10)

    right_frame = ttk.LabelFrame(root, text=" Характеристики породы ")
    right_frame.pack(side="right", padx=20, pady=20, fill="both", expand=True)

    info_text = StringVar()
    info_text.set("Ожидание загрузки фото...")

    info_label = Label(right_frame, textvariable=info_text, justify="left",
                          font=("Segoe UI", 13), anchor="nw", wraplength=400,
                          bg="white", padx=10, pady=10)
    info_label.pack(padx=15, pady=15, fill="both", expand=True)

    root.mainloop()

def show_breed_info(breed_name):
    breed_obj = select_breed_info(breed_name)

    if breed_obj:
        if breed_obj.name == "Chow":
            breed_obj.name = "Чау чау"
        details = (
            f"Порода: {breed_obj.name}\n"
            f"Размер: {breed_obj.size}\n\n"
            f"Тип шерсти: {breed_obj.fur_type}\n\n"
            f"Активность: {breed_obj.activity_level}\n\n"
            f"Для детей: {breed_obj.kid_friendly}\n\n"
            f"Обучаемость: {breed_obj.train_difficulty}\n"
        )
        info_text.set(details)
    else:
        info_text.set(f"Порода '{breed_name}' не найдена в базе данных.\nПроверьте правильность написания.")


def select_photo():
    file_path = filedialog.askopenfilename(
        filetypes=[("Image files", "*.jpg *.jpeg *.png")]
    )

    if file_path:
        display_image(file_path)
        root.update_idletasks()

        predicted_breed, confidence = predict_breed(file_path)

        is_correct = messagebox.askyesno(
            "Результат классификации",
            f"Нейросеть считает, что это: {predicted_breed}\nУверенность: {confidence:.2f}%\n\nЭто верно?"
        )

        final_breed = ""
        if is_correct:
            final_breed = predicted_breed
        else:
            final_breed = simpledialog.askstring(
                "Уточнение",
                "Введите правильную породу (на английском, как в БД):"
            )

        if final_breed:
            register_dog(final_breed,file_path)
            show_breed_info(final_breed)


def display_image(img_path):
    global current_img_display
    img = Image.open(img_path)
    img.thumbnail((500, 500))
    current_img_display = ImageTk.PhotoImage(img)
    canvas.delete("all")
    canvas.create_image(250, 250, image=current_img_display)


import sqlite3
import csv


def manual_export(db_path, table_name, output_file):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    cursor.execute(f"SELECT * FROM {table_name}")

    column_names = [description[0] for description in cursor.description]

    with open(output_file, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(column_names)
        writer.writerows(cursor.fetchall())

    conn.close()