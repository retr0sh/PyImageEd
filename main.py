from tkinter import *
from tkinter import filedialog, ttk

from PIL import Image, ImageTk, ImageFilter


current_image = None
current_photo = None
current_file_path = ''
img_label = None


def resize_w(image, max_width, max_height):
    width, height = image.size

    width_ratio = max_width / width
    height_ratio = max_height / height

    scale_factor = min(width_ratio, height_ratio)

    new_width = int(width * scale_factor)
    new_height = int(height * scale_factor)

    return image.resize((new_width, new_height), Image.Resampling.LANCZOS)


def open_folder():
    global current_image, current_photo, current_file_path, img_label

    file_path = filedialog.askopenfilename(title="Select photo", filetypes=[("Image files", "*.jpg *.jpeg *.png *.bmp *.gif")])
    if not file_path: return

    path_box.delete(0, END)
    path_box.insert(0, file_path)
    current_file_path = file_path

    try:
        img = Image.open(file_path)
        current_image = img.copy()

        display_img = resize_w(img, 460, 450)
        current_photo = ImageTk.PhotoImage(display_img)

        if img_label is None:
            img_label = Label(window, image=current_photo)
            img_label.image = current_photo
            img_label.place(x=10, y=40)
        else:
            img_label.config(image=current_photo)
            img_label.image = current_photo

    except Exception as e:
        print(f"Error opening image: {e}")

    except:
        print("Error")


def save_image():
    global current_image, current_file_path

    if current_image is None:
        print("No image to save")
        return

    save_path = filedialog.asksaveasfilename(
        defaultextension=".png",
        filetypes=[("PNG files", "*.png"),
                   ("JPEG files", "*.jpeg"),
                   ("JPG files", "*.jpg"),
                   ("BMP files", "*.bmp"),
                   ("GIF files", "*.gif"),
                   ("All files", "*.*")]
    )

    if save_path:
        try:
            current_image.save(save_path)
            print(f"Image saved to {save_path}")
        except Exception as e:
            print(f"Error saving image: {e}")


def flip():
    global current_image, current_photo, img_label

    if current_image is None:
        print("No image loaded")
        return

    try:
        flipped_img = current_image.transpose(Image.FLIP_LEFT_RIGHT)
        current_image = flipped_img.copy()

        display_img = resize_w(flipped_img, 460, 450)
        current_photo = ImageTk.PhotoImage(display_img)

        if img_label is not None:
            img_label.config(image=current_photo)
            img_label.image = current_photo

    except Exception as e:
        print(f"Error flipping image: {e}")


def rotate():
    global current_image, current_photo, img_label
    if current_image is None:
        print("No image loaded")
        return

    try:
        rotated_img = current_image.rotate(90, expand=True)
        current_image = rotated_img.copy()

        display_img = resize_w(rotated_img, 460, 450)
        current_photo = ImageTk.PhotoImage(display_img)

        if img_label is not None:
            img_label.config(image=current_photo)
            img_label.image = current_photo

    except Exception as e:
        print(f"Error rotating image: {e}")


def blur():
    get_blur = blur_scale.get()
    if get_blur == '': get_blur = 1
    if int(get_blur) > 10: get_blur = 10
    if int(get_blur) < 1: get_blur = 1

    global current_image, current_photo, img_label
    if current_image is None:
        print("No image loaded")
        return

    try:
        for i in range(int(get_blur)):
            blured_img = current_image.filter(ImageFilter.BLUR)
            current_image = blured_img.copy()

        display_img = resize_w(blured_img, 460, 450)
        current_photo = ImageTk.PhotoImage(display_img)

        if img_label is not None:
            img_label.config(image=current_photo)
            img_label.image = current_photo

    except Exception as e:
        print(f"Error to blur image: {e}")


def sharpen():
    get_sharp = sharpen_scale.get()
    if get_sharp == '': get_sharp = 1
    if int(get_sharp) > 10: get_sharp = 10
    if int(get_sharp) < 1: get_sharp = 1

    global current_image, current_photo, img_label
    if current_image is None:
        print("No image loaded")
        return

    try:
        for i in range(int(get_sharp)):
            sharpened_img = current_image.filter(ImageFilter.SHARPEN)
            current_image = sharpened_img.copy()

        display_img = resize_w(sharpened_img, 460, 450)
        current_photo = ImageTk.PhotoImage(display_img)

        if img_label is not None:
            img_label.config(image=current_photo)
            img_label.image = current_photo

    except Exception as e:
        print(f"Error to sharpen image: {e}")


def contour():
    get_strength = contour_scale.get()
    if get_strength == '': get_strength = 1
    if int(get_strength) > 10: get_strength = 10
    if int(get_strength) < 1: get_strength = 1

    global current_image, current_photo, img_label
    if current_image is None:
        print("No image loaded")
        return

    try:
        for i in range(int(get_strength)):
            filtered_img = current_image.filter(ImageFilter.CONTOUR)
            current_image = filtered_img.copy()

        display_img = resize_w(filtered_img, 460, 450)
        current_photo = ImageTk.PhotoImage(display_img)

        if img_label is not None:
            img_label.config(image=current_photo)
            img_label.image = current_photo

    except Exception as e:
        print(f"Error to apply contour filter: {e}")


def detail():
    get_strength = detail_scale.get()
    if get_strength == '': get_strength = 1
    if int(get_strength) > 10: get_strength = 10
    if int(get_strength) < 1: get_strength = 1

    global current_image, current_photo, img_label
    if current_image is None:
        print("No image loaded")
        return

    try:
        for i in range(int(get_strength)):
            filtered_img = current_image.filter(ImageFilter.DETAIL)
            current_image = filtered_img.copy()

        display_img = resize_w(filtered_img, 460, 450)
        current_photo = ImageTk.PhotoImage(display_img)

        if img_label is not None:
            img_label.config(image=current_photo)
            img_label.image = current_photo

    except Exception as e:
        print(f"Error to apply detail filter: {e}")


def edge_enhance():
    get_strength = edge_enhance_scale.get()
    if get_strength == '': get_strength = 1
    if int(get_strength) > 10: get_strength = 10
    if int(get_strength) < 1: get_strength = 1

    global current_image, current_photo, img_label
    if current_image is None:
        print("No image loaded")
        return

    try:
        for i in range(int(get_strength)):
            filtered_img = current_image.filter(ImageFilter.EDGE_ENHANCE)
            current_image = filtered_img.copy()

        display_img = resize_w(filtered_img, 460, 450)
        current_photo = ImageTk.PhotoImage(display_img)

        if img_label is not None:
            img_label.config(image=current_photo)
            img_label.image = current_photo

    except Exception as e:
        print(f"Error to apply edge enhance filter: {e}")


def edge_enhance_more():
    get_strength = edge_enhance_more_scale.get()
    if get_strength == '': get_strength = 1
    if int(get_strength) > 10: get_strength = 10
    if int(get_strength) < 1: get_strength = 1

    global current_image, current_photo, img_label
    if current_image is None:
        print("No image loaded")
        return

    try:
        for i in range(int(get_strength)):
            filtered_img = current_image.filter(ImageFilter.EDGE_ENHANCE_MORE)
            current_image = filtered_img.copy()

        display_img = resize_w(filtered_img, 460, 450)
        current_photo = ImageTk.PhotoImage(display_img)

        if img_label is not None:
            img_label.config(image=current_photo)
            img_label.image = current_photo

    except Exception as e:
        print(f"Error to apply edge enhance more filter: {e}")


def emboss():
    get_strength = emboss_scale.get()
    if get_strength == '': get_strength = 1
    if int(get_strength) > 10: get_strength = 10
    if int(get_strength) < 1: get_strength = 1

    global current_image, current_photo, img_label
    if current_image is None:
        print("No image loaded")
        return

    try:
        for i in range(int(get_strength)):
            filtered_img = current_image.filter(ImageFilter.EMBOSS)
            current_image = filtered_img.copy()

        display_img = resize_w(filtered_img, 460, 450)
        current_photo = ImageTk.PhotoImage(display_img)

        if img_label is not None:
            img_label.config(image=current_photo)
            img_label.image = current_photo

    except Exception as e:
        print(f"Error to apply emboss filter: {e}")


def find_edges():
    get_strength = find_edges_scale.get()
    if get_strength == '': get_strength = 1
    if int(get_strength) > 10: get_strength = 10
    if int(get_strength) < 1: get_strength = 1

    global current_image, current_photo, img_label
    if current_image is None:
        print("No image loaded")
        return

    try:
        for i in range(int(get_strength)):
            filtered_img = current_image.filter(ImageFilter.FIND_EDGES)
            current_image = filtered_img.copy()

        display_img = resize_w(filtered_img, 460, 450)
        current_photo = ImageTk.PhotoImage(display_img)

        if img_label is not None:
            img_label.config(image=current_photo)
            img_label.image = current_photo

    except Exception as e:
        print(f"Error to apply find edges filter: {e}")


def smooth():
    get_strength = smooth_scale.get()
    if get_strength == '': get_strength = 1
    if int(get_strength) > 10: get_strength = 10
    if int(get_strength) < 1: get_strength = 1

    global current_image, current_photo, img_label
    if current_image is None:
        print("No image loaded")
        return

    try:
        for i in range(int(get_strength)):
            filtered_img = current_image.filter(ImageFilter.SMOOTH)
            current_image = filtered_img.copy()

        display_img = resize_w(filtered_img, 460, 450)
        current_photo = ImageTk.PhotoImage(display_img)

        if img_label is not None:
            img_label.config(image=current_photo)
            img_label.image = current_photo

    except Exception as e:
        print(f"Error to apply smooth filter: {e}")


def smooth_more():
    get_strength = smooth_more_scale.get()
    if get_strength == '': get_strength = 1
    if int(get_strength) > 10: get_strength = 10
    if int(get_strength) < 1: get_strength = 1

    global current_image, current_photo, img_label
    if current_image is None:
        print("No image loaded")
        return

    try:
        for i in range(int(get_strength)):
            filtered_img = current_image.filter(ImageFilter.SMOOTH_MORE)
            current_image = filtered_img.copy()

        display_img = resize_w(filtered_img, 460, 450)
        current_photo = ImageTk.PhotoImage(display_img)

        if img_label is not None:
            img_label.config(image=current_photo)
            img_label.image = current_photo

    except Exception as e:
        print(f"Error to apply smooth more filter: {e}")

def add_sticker():
    global current_image, current_photo, img_label

    file_path = filedialog.askopenfilename(title="Select sticker",filetypes=[("Image files", "*.jpg *.jpeg *.png *.bmp *.gif")])
    if not file_path: return

    if current_image is None:
        print("No image to add sticker")
        return

    try:
        sticker = Image.open(file_path)
        result_img = current_image.copy()

        max_sticker_width = int(result_img.width * 0.3)
        sticker.thumbnail((max_sticker_width, max_sticker_width), Image.Resampling.LANCZOS)

        pos_x = result_img.width - sticker.width - 20
        pos_y = result_img.height - sticker.height - 20

        if sticker.mode == 'RGBA':
            result_img.paste(sticker, (pos_x, pos_y), sticker)
        else:
            result_img.paste(sticker, (pos_x, pos_y))

        current_image = result_img.copy()

        display_img = resize_w(result_img, 460, 450)
        current_photo = ImageTk.PhotoImage(display_img)

        if img_label is not None:
            img_label.config(image=current_photo)
            img_label.image = current_photo

    except Exception as e:
        print(f"Error to add sticker: {e}")




window = Tk()
window.iconbitmap("icon.ico")
window.title("Python Image Editor")
window.geometry("760x540")
window.resizable(False, False)


path_box = ttk.Entry(window, width=63)
path_box.place(x=10, y=10)

path_button = ttk.Button(window, text="Browse", command=open_folder)
path_button.place(x=400, y=9)


flip_button = ttk.Button(window, text="Flip <->", command=flip)
flip_button.place(x=510, y=10)

rotate_button = ttk.Button(window, text="Rotate", command=rotate)
rotate_button.place(x=510, y=40)


blur_button = ttk.Button(window, text="Blur", command=blur)
blur_button.place(x=590, y=10)

blur_scale = ttk.Spinbox(window, from_=1, to=10, width=5)
blur_scale.set(1)
blur_scale.place(x=605, y=40)


sharpen_button = ttk.Button(window, text="Sharpen", command=sharpen)
sharpen_button.place(x=670, y=10)

sharpen_scale = ttk.Spinbox(window, from_=1, to=10, width=5)
sharpen_scale.set(1)
sharpen_scale.place(x=685, y=40)


contour_button = ttk.Button(window, text="Contour", command=contour)
contour_button.place(x=510, y=80)

contour_scale = ttk.Spinbox(window, from_=1, to=10, width=5)
contour_scale.set(1)
contour_scale.place(x=525, y=110)


detail_button = ttk.Button(window, text="Detail", command=detail)
detail_button.place(x=590, y=80)

detail_scale = ttk.Spinbox(window, from_=1, to=10, width=5)
detail_scale.set(1)
detail_scale.place(x=605, y=110)


edge_enhance_button = ttk.Button(window, text="Edge Enhance", command=edge_enhance)
edge_enhance_button.place(x=670, y=80)

edge_enhance_scale = ttk.Spinbox(window, from_=1, to=10, width=5)
edge_enhance_scale.set(1)
edge_enhance_scale.place(x=685, y=110)


edge_enhance_more_button = ttk.Button(window, text="Edge +", command=edge_enhance_more)
edge_enhance_more_button.place(x=510, y=140)

edge_enhance_more_scale = ttk.Spinbox(window, from_=1, to=10, width=5)
edge_enhance_more_scale.set(1)
edge_enhance_more_scale.place(x=525, y=170)


emboss_button = ttk.Button(window, text="Emboss", command=emboss)
emboss_button.place(x=590, y=140)

emboss_scale = ttk.Spinbox(window, from_=1, to=10, width=5)
emboss_scale.set(1)
emboss_scale.place(x=605, y=170)


find_edges_button = ttk.Button(window, text="Find Edges", command=find_edges)
find_edges_button.place(x=670, y=140)

find_edges_scale = ttk.Spinbox(window, from_=1, to=10, width=5)
find_edges_scale.set(1)
find_edges_scale.place(x=685, y=170)


smooth_button = ttk.Button(window, text="Smooth", command=smooth)
smooth_button.place(x=510, y=200)

smooth_scale = ttk.Spinbox(window, from_=1, to=10, width=5)
smooth_scale.set(1)
smooth_scale.place(x=525, y=230)


smooth_more_button = ttk.Button(window, text="Smooth +", command=smooth_more)
smooth_more_button.place(x=590, y=200)

smooth_more_scale = ttk.Spinbox(window, from_=1, to=10, width=5)
smooth_more_scale.set(1)
smooth_more_scale.place(x=605, y=230)


add_sticker_button = ttk.Button(window, text="Add Sticker", command=add_sticker)
add_sticker_button.place(x=100, y=500)


save_button = ttk.Button(window, text="Save", command=save_image)
save_button.place(x=10, y=500)


window.mainloop()