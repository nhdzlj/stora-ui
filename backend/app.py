from flask import Flask, jsonify
from flask_cors import CORS
import subprocess
import json

app = Flask(__name__)
# 允许来自前端(通常是不同端口)的跨域请求
CORS(app, resources={r"/api/*": {"origins": "*"}})

def get_storage_overview_mock():
    """
    提供模拟数据，以便在任何系统上都能演示。
    数据结构模仿真实命令的输出。
    """
    return {
        "total_bytes": 4000 * 1024**3,  # 4TB
        "used_bytes": 1250 * 1024**3,   # 1.25TB
        "physical_disks": [
            {
                "name": "nvme0n1",
                "model": "Samsung 970 EVO Plus 1TB",
                "size_bytes": 1000 * 1024**3,
                "health_status": "良好"
            },
            {
                "name": "sda",
                "model": "WDC WD40EZAZ-00SF3B0 4TB",
                "size_bytes": 4000 * 1024**3,
                "health_status": "良好"
            }
        ],
        "filesystems": [
            {
                "filesystem": "/dev/nvme0n1p2",
                "mountpoint": "/",
                "size_bytes": 950 * 1024**3,
                "used_bytes": 450 * 1024**3
            },
            {
                "filesystem": "/dev/sda1",
                "mountpoint": "/data",
                "size_bytes": 3900 * 1024**3,
                "used_bytes": 800 * 1024**3
            }
        ]
    }

def get_storage_overview_real():
    """
    在真实的 Debian/Ubuntu 系统上执行命令获取数据。
    注意：运行此代码可能需要适当的权限。
    """
    try:
        # 获取块设备信息（包含挂载点）
        lsblk_proc = subprocess.run(
            ['lsblk', '-J', '-b', '-o', 'NAME,SIZE,MODEL,TYPE,MOUNTPOINT'],
            stdout=subprocess.PIPE, stderr=subprocess.PIPE, universal_newlines=True, check=True
        )
        lsblk_data = json.loads(lsblk_proc.stdout)
        
        # 获取文件系统使用情况（包含挂载点和文件系统类型）
        df_proc = subprocess.run(
            ['df', '-B1', '--output=source,fstype,size,used,target'],
            stdout=subprocess.PIPE, stderr=subprocess.PIPE, universal_newlines=True, check=True
        )
        df_lines = df_proc.stdout.strip().split('\n')[1:]

        # --- 数据处理 ---
        physical_disks = []
        for device in lsblk_data.get('blockdevices', []):
            if device.get('type') == 'disk':
                # 简化 S.M.A.R.T. 检测
                health_status = "良好"
                model = device.get('model', '未知型号')
                if model and len(model) > 20:
                    model = model[:20] + '...'
                physical_disks.append({
                    "name": device.get('name'),
                    "model": model or '未知型号',
                    "size_bytes": int(device.get('size', 0)),
                    "health_status": health_status
                })

        filesystems = []
        total_used = 0
        total_size = 0
        
        for line in df_lines:
            parts = line.split()
            if len(parts) >= 5 and parts[0].startswith('/dev/'):
                filesystem = parts[0]
                # 跳过loop设备
                if 'loop' in filesystem:
                    continue
                    
                mountpoint = parts[4]
                if mountpoint == '/':
                    mountpoint = '根分区'
                elif mountpoint.startswith('/snap/'):
                    continue  # 跳过snap应用
                    
                size_bytes = int(parts[2])
                used_bytes = int(parts[3])
                
                filesystems.append({
                    "filesystem": filesystem,
                    "mountpoint": mountpoint,
                    "size_bytes": size_bytes,
                    "used_bytes": used_bytes
                })
                total_used += used_bytes
                total_size += size_bytes
        
        return {
            "total_bytes": total_size,
            "used_bytes": total_used,
            "physical_disks": physical_disks,
            "filesystems": filesystems
        }

    except (subprocess.CalledProcessError, FileNotFoundError, json.JSONDecodeError) as e:
        # 如果命令执行失败，返回错误信息
        error_msg = f"获取系统数据失败: {str(e)}"
        if "lsblk" in str(e):
            error_msg += " (可能需要安装util-linux包)"
        elif "permission" in str(e).lower():
            error_msg += " (可能需要更高权限)"
        return {"error": error_msg}, 500


@app.route('/api/storage/overview')
def storage_overview():
    # --- 切换开关 ---
    # 使用真实系统数据
    data = get_storage_overview_real() 
    
    if "error" in data:
        return jsonify(data), 500
    return jsonify(data)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)