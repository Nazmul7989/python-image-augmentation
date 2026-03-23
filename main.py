import albumentations as A
import cv2
import os
import glob

# ১. সেটিংস (আপনার ফোল্ডার পাথ এখানে দিন)
input_folder = './images/prolapse_of_anus'  # যেখানে আপনার ২০টি ছবি আছে
output_folder = './dataset/prolapse_of_anus'  # যেখানে ২০০টি ছবি সেভ হবে
images_to_generate_per_image = 9  # প্রতিটি ছবি থেকে ১০টি করে তৈরি হবে

# আউটপুট ফোল্ডার না থাকলে তৈরি করা
if not os.path.exists(output_folder):
    os.makedirs(output_folder)

# ২. অগমেন্টেশন পাইপলাইন তৈরি (১০ গুণ করার জন্য ভ্যারিয়েশন)
transform = A.Compose([
    A.HorizontalFlip(p=0.5),
    A.RandomRotate90(p=0.5),
    A.Rotate(limit=30, p=0.7),
    A.RandomBrightnessContrast(p=0.5),
    A.RGBShift(r_shift_limit=15, g_shift_limit=15, b_shift_limit=15, p=0.5),
    A.Blur(blur_limit=3, p=0.3),
    A.RandomGamma(p=0.3),
    A.Affine(
        translate_percent={"x": (-0.0625, 0.0625), "y": (-0.0625, 0.0625)},  # Shift
        scale=(0.9, 1.1),  # Scale
        rotate=(-45, 45),  # Rotate
        p=0.5
    )
])

# ৩. সব ধরণের ইমেজ ফরম্যাট খোঁজা (.jpg, .jpeg, .png)
extensions = ['*.jpg', '*.jpeg', '*.png', '*.JPG', '*.JPEG', '*.PNG']
image_paths = []
for ext in extensions:
    image_paths.extend(glob.glob(os.path.join(input_folder, ext)))

print(f"Total images found: {len(image_paths)}")

for img_path in image_paths:
    image = cv2.imread(img_path)
    if image is None:
        print(f"Could not read {img_path}, skipping.")
        continue

    image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

    # ফাইল নেম এবং এক্সটেনশন আলাদা করা
    file_name = os.path.basename(img_path)
    base_name = os.path.splitext(file_name)[0]

    for i in range(images_to_generate_per_image):
        augmented = transform(image=image)
        transformed_image = augmented['image']

        final_image = cv2.cvtColor(transformed_image, cv2.COLOR_RGB2BGR)

        # সব নতুন ছবি .jpg ফরম্যাটে সেভ হবে (ট্রেনিংয়ের জন্য সুবিধাজনক)
        save_path = os.path.join(output_folder, f"{base_name}_aug_{i}.jpg")
        cv2.imwrite(save_path, final_image)

print(f"Success! Augmented images are saved in '{output_folder}'")