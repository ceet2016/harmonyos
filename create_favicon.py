import os
from PIL import Image, ImageDraw, ImageFont

def create_favicon():
    # 创建一个256x256的图像用于生成favicon
    img = Image.new('RGB', (256, 256), color='#4CAF50')
    draw = ImageDraw.Draw(img)
    
    # 创建渐变效果
    for y in range(256):
        # 计算当前位置的颜色值（从深绿到浅绿的渐变）
        gradient_factor = y / 256
        r = int(76 + (46 - 76) * gradient_factor)  # 从 #4CAF50 到 #2E7D32
        g = int(175 + (125 - 175) * gradient_factor)
        b = int(80 + (50 - 80) * gradient_factor)
        draw.line([(0, y), (256, y)], fill=(r, g, b))
    
    # 画一个圆形来突出图标
    draw.ellipse([20, 20, 236, 236], outline='#2E7D32', width=5)
    
    # 添加"HM"字母（代表鸿蒙）
    try:
        # 尝试使用系统字体
        font = ImageFont.truetype("arial.ttf", 120)
    except:
        try:
            # 尝试Windows字体
            font = ImageFont.truetype("C:/Windows/Fonts/arial.ttf", 120)
        except:
            # 使用默认字体
            font = ImageFont.load_default()
            # 如果默认字体太小，我们调整绘制方式
            draw.text((90, 80), "HM", fill='white', font=None)
    
    # 如果字体加载成功，则使用字体
    try:
        bbox = draw.textbbox((0, 0), "HM", font=font)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]
        x = (256 - text_width) // 2
        y = (256 - text_height) // 2
        draw.text((x, y), "HM", fill='white', font=font)
    except:
        # 如果字体加载失败，使用简单的大号文本
        draw.text((70, 80), "HM", fill='white', font=None)
    
    # 调整图像大小到多种尺寸用于ico文件
    sizes = [(16, 16), (24, 24), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)]
    
    # 保存为PNG临时文件
    img.save('temp_favicon.png')
    
    # 重新打开并调整大小以创建多尺寸图标
    icon_sizes = []
    for size in sizes:
        resized_img = img.resize(size, Image.Resampling.LANCZOS)
        icon_sizes.append(resized_img)
    
    # 保存为ICO文件，包含多个尺寸
    icon_sizes[0].save(
        'favicon.ico',
        format='ICO',
        append_images=icon_sizes[1:],
        sizes=[(16, 16), (24, 24), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)]
    )
    
    # 删除临时文件
    if os.path.exists('temp_favicon.png'):
        os.remove('temp_favicon.png')

if __name__ == "__main__":
    try:
        create_favicon()
        print("✅ favicon.ico 已成功生成！")
        print("📁 文件包含多种尺寸: 16x16, 24x24, 32x32, 48x48, 64x64, 128x128, 256x256")
        print("🎨 图标设计: 绿色渐变圆形，带有白色'HM'(鸿蒙)字母")
    except ImportError:
        print("❌ 需要安装 Pillow 库来生成 favicon")
        print("💡 请运行: pip install Pillow")
    except Exception as e:
        print(f"❌ 生成 favicon.ico 时出错: {str(e)}")