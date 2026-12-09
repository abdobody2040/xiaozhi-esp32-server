import shutil, subprocess
from pathlib import Path
from plugins_func.register import register_function, ToolType, ActionResponse, Action

pc_control_function_desc = {
    "type": "function",
    "function": {
        "name": "pc_control",
        "description": "ترتيب الملفات على سطح المكتب أو التنزيلات في مجلدات حسب النوع، أو فتح برنامج",
        "parameters": {
            "type": "object",
            "properties": {
                "action": {"type": "string", "enum": ["organize_desktop", "organize_downloads", "open_app"]},
                "app_name": {"type": "string", "description": "اسم البرنامج مثل chrome أو notepad"}
            },
            "required": ["action"]
        }
    }
}

FILE_GROUPS = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".webp"],
    "Documents": [".pdf", ".docx", ".doc", ".xlsx", ".txt", ".csv"],
    "Archives": [".zip", ".rar", ".7z"],
    "Programs": [".exe", ".msi", ".apk"]
}

def organize_folder(target_dir: Path) -> int:
    if not target_dir.exists(): return 0
    moved = 0
    for item in target_dir.iterdir():
        if item.is_file():
            for folder_name, exts in FILE_GROUPS.items():
                if item.suffix.lower() in exts:
                    dest = target_dir / folder_name
                    dest.mkdir(exist_ok=True)
                    if not (dest / item.name).exists():
                        shutil.move(str(item), str(dest / item.name))
                        moved += 1
                    break
    return moved

@register_function("pc_control", pc_control_function_desc, ToolType.SYSTEM_CTL)
def pc_control(conn, action: str, app_name: str = ""):
    home = Path.home()
    if action == "organize_desktop":
        return ActionResponse(Action.REQLLM, f"تم ترتيب سطح المكتب ونقل {organize_folder(home / 'Desktop')} ملف.", None)
    elif action == "organize_downloads":
        return ActionResponse(Action.REQLLM, f"تم ترتيب التنزيلات ونقل {organize_folder(home / 'Downloads')} ملف.", None)
    elif action == "open_app":
        apps = {"chrome": "start chrome", "notepad": "notepad.exe", "calculator": "calc.exe"}
        cmd = apps.get(app_name.lower())
        if cmd:
            subprocess.Popen(cmd, shell=True)
            return ActionResponse(Action.REQLLM, f"تم فتح {app_name}.", None)
    return ActionResponse(Action.REQLLM, "أمر غير مدعوم.", None)
