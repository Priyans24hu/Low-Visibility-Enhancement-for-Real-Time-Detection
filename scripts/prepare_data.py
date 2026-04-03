import os
import glob
import xml.etree.ElementTree as ET
import shutil
from sklearn.model_selection import train_test_split

def convert_voc_to_yolo(xml_file, output_txt, classes):
    tree = ET.parse(xml_file)
    root = tree.getroot()
    
    size = root.find('size')
    w = int(size.find('width').text)
    h = int(size.find('height').text)
    
    with open(output_txt, 'w') as out_file:
        for obj in root.iter('object'):
            difficult = obj.find('difficult').text if obj.find('difficult') is not None else '0'
            cls_name = obj.find('name').text
            if cls_name not in classes or int(difficult) == 1:
                continue
            cls_id = classes.index(cls_name)
            xmlbox = obj.find('bndbox')
            
            x_min = float(xmlbox.find('xmin').text)
            x_max = float(xmlbox.find('xmax').text)
            y_min = float(xmlbox.find('ymin').text)
            y_max = float(xmlbox.find('ymax').text)
            
            # YOLO format: x_center, y_center, width, height (normalized)
            x_center = ((x_min + x_max) / 2) / w
            y_center = ((y_min + y_max) / 2) / h
            width = (x_max - x_min) / w
            height = (y_max - y_min) / h
            
            out_file.write(f"{cls_id} {x_center} {y_center} {width} {height}\n")

def main():
    # Source paths (from prompt)
    SOURCE_DIR = r"C:\Users\chira\Downloads\archive"
    IMG_DIR = os.path.join(SOURCE_DIR, "images")
    XML_DIR = os.path.join(SOURCE_DIR, "annotations")
    
    # Target paths
    TARGET_DIR = r"C:\Users\chira\c\low_visibility_project\data"
    os.makedirs(TARGET_DIR, exist_ok=True)
    
    dirs = ['images/train', 'images/val', 'labels/train', 'labels/val']
    for d in dirs:
        os.makedirs(os.path.join(TARGET_DIR, d), exist_ok=True)
        
    classes = ['With Helmet', 'Without Helmet']
    
    print("Gathering files...")
    all_imgs = glob.glob(os.path.join(IMG_DIR, "*.png")) + glob.glob(os.path.join(IMG_DIR, "*.jpg"))
    img_basenames = [os.path.splitext(os.path.basename(img))[0] for img in all_imgs]
    
    # Split using scikit-learn
    train_names, val_names = train_test_split(img_basenames, test_size=0.2, random_state=42)
    
    def process_split(names, split_name):
        print(f"Processing {split_name} split...")
        for name in names:
            # Copy image
            img_src1 = os.path.join(IMG_DIR, f"{name}.png")
            img_src2 = os.path.join(IMG_DIR, f"{name}.jpg")
            img_src = img_src1 if os.path.exists(img_src1) else (img_src2 if os.path.exists(img_src2) else None)
            
            if not img_src: continue
                
            img_ext = os.path.splitext(img_src)[1]
            img_dst = os.path.join(TARGET_DIR, f"images/{split_name}", f"{name}{img_ext}")
            shutil.copy(img_src, img_dst)
            
            # Process label
            xml_src = os.path.join(XML_DIR, f"{name}.xml")
            txt_dst = os.path.join(TARGET_DIR, f"labels/{split_name}", f"{name}.txt")
            
            if os.path.exists(xml_src):
                convert_voc_to_yolo(xml_src, txt_dst, classes)
            else:
                # Create empty label if no XML exists (background image)
                open(txt_dst, 'w').close()
                
    process_split(train_names, 'train')
    process_split(val_names, 'val')
    
    # Create dataset.yaml
    yaml_path = os.path.join(TARGET_DIR, "dataset.yaml")
    with open(yaml_path, "w") as f:
        f.write(f"path: {TARGET_DIR}\n")
        f.write("train: images/train\n")
        f.write("val: images/val\n")
        f.write("\n")
        f.write(f"nc: {len(classes)}\n")
        f.write(f"names: {classes}\n")
        
    print(f"Data preparation complete! YOLO dataset saved at {TARGET_DIR}")

if __name__ == "__main__":
    main()
