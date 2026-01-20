import os
import json
import urllib.parse
from datetime import datetime, timedelta
import uuid
import re

def generate_uuid():
    """生成UUID"""
    return str(uuid.uuid4())

def format_date_display(date_str):
    """格式化日期显示"""
    date_obj = datetime.strptime(date_str, '%Y-%m-%d')
    return f"{date_obj.year}年{date_obj.month:02d}月{date_obj.day:02d}日"

def is_valid_domain(domain):
    """验证是否为有效域名"""
    domain_regex = r'^[a-zA-Z0-9][a-zA-Z0-9-]{1,61}[a-zA-Z0-9](\.[a-zA-Z0-9][a-zA-Z0-9-]{1,61}[a-zA-Z0-9])*$'
    return re.match(domain_regex, domain) is not None

def create_certificate_html(website_name, cert_date_str, cert_number, expire_date_str):
    """创建认证页面HTML内容"""
    # 格式化日期显示
    cert_date_formatted = format_date_display(cert_date_str)
    expire_date_formatted = format_date_display(expire_date_str)
    
    # 生成二维码URL
    qr_url = website_name
    if not website_name.startswith(('http://', 'https://')):
        if is_valid_domain(website_name):
            qr_url = 'https://' + website_name
    
    # 编码URL
    encoded_qr_url = urllib.parse.quote(qr_url, safe='')
    
    # 创建HTML内容
    certificate_html = f'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>鸿蒙网站认证 - 已认证</title>
    <link rel="icon" type="image/x-icon" href="https://harmonyos.cyou/favicon.ico">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css">
    <style>
        /* 重置默认样式 */
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}

        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            margin: 0;
            padding: 0;
            background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
            min-height: 100vh;
            display: flex;
            align-items: center;
            justify-content: center;
        }}

        .certification-display {{
            background: white;
            border-radius: 20px;
            box-shadow: 0 15px 50px rgba(0, 0, 0, 0.1);
            width: 90%;
            max-width: 800px;
            overflow: hidden;
            margin: 20px;
        }}

        .cert-header {{
            background: linear-gradient(135deg, #4CAF50 0%, #2E7D32 100%);
            color: white;
            padding: 50px 30px 40px;
            text-align: center;
        }}

        .cert-badge {{
            width: 80px;
            height: 80px;
            background: white;
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            border: 4px solid #4CAF50;
            margin: 0 auto 20px;
        }}

        .cert-badge i {{
            font-size: 36px;
            color: #4CAF50;
        }}

        .cert-title {{
            font-size: 28px;
            margin: 10px 0 10px;
        }}

        .cert-subtitle {{
            font-size: 16px;
            opacity: 0.9;
            margin: 0;
        }}

        .cert-body {{
            padding: 40px;
        }}

        .cert-info {{
            margin-bottom: 30px;
        }}

        .info-item {{
            display: flex;
            margin-bottom: 15px;
            padding-bottom: 15px;
            border-bottom: 1px solid #eee;
        }}

        .info-label {{
            font-weight: bold;
            color: #333;
            width: 120px;
            flex-shrink: 0;
        }}

        .info-value {{
            color: #666;
            flex-grow: 1;
        }}

        .verification-status {{
            display: flex;
            align-items: center;
            margin-top: 20px;
            padding: 15px;
            background: #e8f5e9;
            border-radius: 10px;
            border-left: 4px solid #4CAF50;
        }}

        .status-icon {{
            color: #4CAF50;
            font-size: 24px;
            margin-right: 15px;
        }}

        .status-text {{
            flex-grow: 1;
        }}

        .status-text h3 {{
            margin: 0 0 5px 0;
            color: #2E7D32;
        }}

        .status-text p {{
            margin: 0;
            color: #666;
            font-size: 14px;
        }}

        .qr-code {{
            text-align: center;
            margin-top: 30px;
            padding-top: 30px;
            border-top: 1px solid #eee;
        }}

        .qr-placeholder {{
            width: 150px;
            height: 150px;
            margin: 0 auto;
            display: flex;
            align-items: center;
            justify-content: center;
            border-radius: 10px;
            border: 1px solid #eee;
        }}

        .qr-placeholder img {{
            width: 100%;
            height: 100%;
            object-fit: contain;
        }}

        .qr-text {{
            text-align: center;
            margin-top: 15px;
            color: #666;
            font-size: 14px;
        }}

        .cert-footer {{
            background: #f9f9f9;
            padding: 20px;
            text-align: center;
            color: #666;
            font-size: 14px;
            border-top: 1px solid #eee;
        }}
        
        /* 认证标识样式 */
        .cert-badge-small {{
            display: inline-block;
            padding: 5px 10px;
            background: linear-gradient(135deg, #4CAF50 0%, #2E7D32 100%);
            color: white;
            border-radius: 4px;
            font-size: 12px;
            text-decoration: none;
            cursor: pointer;
            transition: all 0.3s ease;
        }}

        .cert-badge-small:hover {{
            transform: scale(1.05);
            box-shadow: 0 4px 8px rgba(0,0,0,0.2);
        }}

        .cert-badge-small i {{
            margin-right: 5px;
        }}

        .embed-instructions {{
            margin-top: 20px;
            padding: 15px;
            background: #f0f0f0;
            border-radius: 8px;
            border-left: 4px solid #4CAF50;
        }}

        .embed-instructions h3 {{
            margin-top: 0;
            color: #2E7D32;
        }}

        .embed-code {{
            background: #2b2b2b;
            color: #f8f8f2;
            padding: 10px;
            border-radius: 4px;
            overflow-x: auto;
            font-family: monospace;
            font-size: 12px;
            margin: 10px 0;
        }}

        @media (max-width: 768px) {{
            .certification-display {{
                width: 95%;
            }}
            
            .cert-header {{
                padding: 40px 20px 30px;
            }}
            
            .cert-badge {{
                width: 70px;
                height: 70px;
                margin: 0 auto 15px;
            }}
            
            .cert-badge i {{
                font-size: 30px;
            }}
            
            .cert-title {{
                font-size: 24px;
            }}
            
            .cert-body {{
                padding: 25px;
            }}
            
            .info-item {{
                flex-direction: column;
            }}
            
            .info-label {{
                width: auto;
                margin-bottom: 5px;
            }}
        }}
    </style>
</head>
<body>
    <div class="certification-display">
        <div class="cert-header">
            <div class="cert-badge">
                <i class="fas fa-check-circle"></i>
            </div>
            <h1 class="cert-title">鸿蒙网站认证</h1>
            <p class="cert-subtitle">鸿蒙生态权威认证，确保网站真实性与安全性</p>
        </div>
        
        <div class="cert-body">
            <div class="cert-info">
                <div class="info-item">
                    <div class="info-label">认证网站:</div>
                    <div class="info-value">{website_name}</div>
                </div>
                <div class="info-item">
                    <div class="info-label">认证机构:</div>
                    <div class="info-value">鸿蒙网站认证中心</div>
                </div>
                <div class="info-item">
                    <div class="info-label">认证时间:</div>
                    <div class="info-value">{cert_date_formatted}</div>
                </div>
                <div class="info-item">
                    <div class="info-label">有效期至:</div>
                    <div class="info-value">{expire_date_formatted}</div>
                </div>
                <div class="info-item">
                    <div class="info-label">认证编号:</div>
                    <div class="info-value">{cert_number}</div>
                </div>
                <div class="info-item">
                    <div class="info-label">认证类型:</div>
                    <div class="info-value">鸿蒙生态网站安全认证</div>
                </div>
            </div>
            
            <div class="verification-status">
                <div class="status-icon">
                    <i class="fas fa-shield-alt"></i>
                </div>
                <div class="status-text">
                    <h3>认证状态：已通过验证</h3>
                    <p>该网站已完成身份验证、安全扫描和资质审核，符合鸿蒙网站标准</p>
                </div>
            </div>
            
            <div class="qr-code">
                <div class="qr-placeholder">
                    <img src="https://api.qrserver.com/v1/create-qr-code/?size=150x150&amp;data={encoded_qr_url}" alt="认证网站二维码">
                </div>
                <p class="qr-text">扫码访问认证网站</p>
            </div>
            
            <div class="embed-instructions">
                <h3><i class="fas fa-code"></i> 认证标识代码</h3>
                <p>将以下代码添加到您的网站底部，以展示认证标识：</p>
                <div class="embed-code">
&lt;div style="text-align: center; margin-top: 10px;"&gt;
    &lt;a href="#{cert_number}" style="display: inline-block; padding: 5px 10px; background: linear-gradient(135deg, #4CAF50 0%, #2E7D32 100%); color: white; border-radius: 4px; font-size: 12px; text-decoration: none; cursor: pointer; transition: all 0.3s ease;" onclick="window.open('https://harmonyos.cyou/cert/{cert_number}.html', '_blank'); return false;"&gt;&lt;i class="fas fa-check-circle"&gt;&lt;/i&gt; 鸿蒙安全认证&lt;/a&gt;
&lt;/div&gt;
                </div>
                <p>或者使用这个链接直接跳转到认证页面：</p>
                <div class="embed-code">
&lt;div style="text-align: center; margin-top: 10px;"&gt;
    &lt;a href="https://harmonyos.cyou/cert/{cert_number}.html" style="display: inline-block; padding: 5px 10px; background: linear-gradient(135deg, #4CAF50 0%, #2E7D32 100%); color: white; border-radius: 4px; font-size: 12px; text-decoration: none; cursor: pointer; transition: all 0.3s ease;" target="_blank"&gt;&lt;i class="fas fa-check-circle"&gt;&lt;/i&gt; 鸿蒙安全认证&lt;/a&gt;
&lt;/div&gt;
                </div>
            </div>
        </div>
        
        <div class="cert-footer">
            <p>本认证信息已通过鸿蒙安全技术存证，确保信息不可篡改 | 认证查询编号: {cert_number}</p>
            <p style="margin-top: 10px;">© 2026 鸿蒙网站认证中心. 保留所有权利.</p>
        </div>
    </div>
</body>
</html>'''
    
    return certificate_html

def main():
    print("鸿蒙网站认证页面生成系统")
    print("========================")
    
    # 获取用户输入
    website_name = input("请输入网站名称或URL: ").strip()
    cert_date_str = input("请输入认证时间 (YYYY-MM-DD 格式): ").strip()
    
    # 验证输入
    if not website_name or not cert_date_str:
        print("错误: 请提供所有必需的信息")
        return
    
    # 验证日期格式
    try:
        cert_date = datetime.strptime(cert_date_str, '%Y-%m-%d')
    except ValueError:
        print("错误: 无效的日期格式，请使用 YYYY-MM-DD 格式")
        return
    
    # 计算到期日期
    expire_date = cert_date + timedelta(days=365)  # 一年后
    expire_date_str = expire_date.strftime('%Y-%m-%d')
    
    # 生成认证编号 (UUID + 时间戳)
    uuid_part = generate_uuid()
    timestamp = int(datetime.now().timestamp() * 1000)  # 毫秒时间戳
    cert_number = f"{uuid_part}-{timestamp}"
    
    # 创建认证页面HTML
    certificate_html = create_certificate_html(website_name, cert_date_str, cert_number, expire_date_str)
    
    # 确保cert目录存在
    cert_dir = './cert'
    if not os.path.exists(cert_dir):
        os.makedirs(cert_dir)
    
    # 保存文件到cert目录
    file_path = os.path.join(cert_dir, f"{cert_number}.html")
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(certificate_html)
    
    print("")
    print("✅ 认证页面生成成功!")
    print(f"📄 文件已保存到: {file_path}")
    print("")
    print("📋 认证信息:")
    print(f"   网站名称: {website_name}")
    print(f"   认证时间: {format_date_display(cert_date_str)}")
    print(f"   有效期至: {format_date_display(expire_date_str)}")
    print(f"   认证编号: {cert_number}")
    
    # 生成二维码URL
    qr_url = website_name
    if not website_name.startswith(('http://', 'https://')):
        if is_valid_domain(website_name):
            qr_url = 'https://' + website_name
    print(f"   二维码链接: {qr_url}")
    print("")
    print("📋 认证标识代码已生成，您可以复制以下代码添加到您的网站:")
    print(f"   &lt;div style='text-align: center; margin-top: 10px;'&gt;\n       &lt;a href='./cert/{cert_number}.html' style='display: inline-block; padding: 5px 10px; background: linear-gradient(135deg, #4CAF50 0%, #2E7D32 100%); color: white; border-radius: 4px; font-size: 12px; text-decoration: none; cursor: pointer; transition: all 0.3s ease;' target='_blank'&gt;&lt;i class='fas fa-check-circle'&gt;&lt;/i&gt; 鸿蒙安全认证&lt;/a&gt;\n   &lt;/div&gt;")
    print("")
    print("🎉 认证页面已成功保存到cert文件夹中！")

if __name__ == "__main__":
    main()