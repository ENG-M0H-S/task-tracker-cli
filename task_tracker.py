import json
import os
import sys
from datetime import datetime

class TaskTracker:
    def __init__(self, filename="tasks.json"):
        self.filename = filename
        self.tasks = self.load_tasks()
    
    def load_tasks(self):
        """تحميل المهام من ملف JSON أو إنشاء ملف جديد"""
        try:
            if os.path.exists(self.filename):
                with open(self.filename, 'r', encoding='utf-8') as file:
                    data = json.load(file)
                    return data
            else:
                # إنشاء هيكل بيانات جديد إذا الملف غير موجود
                initial_data = {
                    "tasks": [],
                    "next_id": 1
                }
                return initial_data
        except (json.JSONDecodeError, KeyError) as e:
            print(f"خطأ في تحميل الملف: {e}")
            # إرجاع هيكل بيانات جديد في حالة وجود خطأ
            return {
                "tasks": [],
                "next_id": 1
            }
    
    def save_tasks(self):
        """حفظ المهام إلى ملف JSON"""
        try:
            with open(self.filename, 'w', encoding='utf-8') as file:
                json.dump(self.tasks, file, indent=4, ensure_ascii=False)
            return True
        except Exception as e:
            print(f"خطأ في حفظ الملف: {e}")
            return False
        
    def add_task(self, title, description=""):
        """إضافة مهمة جديدة"""
        try:
            # التأكد من وجود عنوان للمهمة
            if not title or not title.strip():
                print("خطأ: عنوان المهمة مطلوب!")
                return False
            
            # إنشاء المهمة الجديدة
            new_task = {
                "id": self.tasks["next_id"],
                "title": title.strip(),
                "description": description.strip(),
                "status": "todo",  # الحالة الافتراضية
                "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "updated_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
            
            # إضافة المهمة للقائمة وزيادة المعرف التالي
            self.tasks["tasks"].append(new_task)
            self.tasks["next_id"] += 1
            
            # حفظ التغييرات
            if self.save_tasks():
                print(f"تم إضافة المهمة بنجاح! (ID: {new_task['id']})")
                return True
            else:
                print("خطأ في حفظ المهمة!")
                return False
                
        except Exception as e:
            print(f"حدث خطأ غير متوقع أثناء إضافة المهمة: {e}")
            return False
        
        
    def update_task(self, task_id, title=None, description=None):
        """تحديث مهمة"""
        try:
            task_id = int(task_id)
            task = self._find_task_by_id(task_id)
            
            if not task:
                print(f"خطأ: لا توجد مهمة بالمعرف {task_id}!")
                return False
            
            # تحديث الحقول إذا تم تقديمها
            if title is not None:
                if not title.strip():
                    print("خطأ: عنوان المهمة مطلوب!")
                    return False
                task["title"] = title.strip()
            
            if description is not None:
                task["description"] = description.strip()
            
            task["updated_at"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            
            if self.save_tasks():
                print(f"تم تحديث المهمة {task_id} بنجاح!")
                return True
            else:
                print("خطأ في حفظ التغييرات!")
                return False
                
        except ValueError:
            print("خطأ: معرف المهمة يجب أن يكون رقماً!")
            return False
        except Exception as e:
            print(f"حدث خطأ غير متوقع أثناء تحديث المهمة: {e}")
            return False

    def delete_task(self, task_id):
        """حذف مهمة"""
        try:
            task_id = int(task_id)
            
            for i, task in enumerate(self.tasks["tasks"]):
                if task["id"] == task_id:
                    del self.tasks["tasks"][i]
                    if self.save_tasks():
                        print(f"تم حذف المهمة {task_id} بنجاح!")
                        return True
                    else:
                        print("خطأ في حفظ التغييرات!")
                        return False
            
            print(f"خطأ: لا توجد مهمة بالمعرف {task_id}!")
            return False
            
        except ValueError:
            print("خطأ: معرف المهمة يجب أن يكون رقماً!")
            return False
        except Exception as e:
            print(f"حدث خطأ غير متوقع أثناء حذف المهمة: {e}")
            return False

    def _find_task_by_id(self, task_id):
        """دالة مساعدة للعثور على مهمة بواسطة المعرف"""
        for task in self.tasks["tasks"]:
            if task["id"] == task_id:
                return task
        return None

    def mark_in_progress(self, task_id):
        """تحديد حالة المهمة كـ 'قيد التنفيذ'"""
        return self._update_task_status(task_id, "in-progress")

    def mark_done(self, task_id):
        """تحديد حالة المهمة كـ 'منتهية'"""
        return self._update_task_status(task_id, "done")

    def _update_task_status(self, task_id, new_status):
        """دالة مساعدة لتحديث حالة المهمة"""
        try:
            task_id = int(task_id)
            task = self._find_task_by_id(task_id)
            
            if not task:
                print(f"خطأ: لا توجد مهمة بالمعرف {task_id}!")
                return False
            
            task["status"] = new_status
            task["updated_at"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            
            if self.save_tasks():
                print(f"تم تغيير حالة المهمة {task_id} إلى '{new_status}' بنجاح!")
                return True
            else:
                print("خطأ في حفظ التغييرات!")
                return False
                
        except ValueError:
            print("خطأ: معرف المهمة يجب أن يكون رقماً!")
            return False
        except Exception as e:
            print(f"حدث خطأ غير متوقع أثناء تغيير حالة المهمة: {e}")
            return False


  
    def list_tasks(self, status=None):
        """عرض المهام (جميعها أو حسب الحالة)"""
        try:
            tasks_to_display = self.tasks["tasks"]
            
            # تصفية المهام حسب الحالة إذا تم تحديدها
            if status:
                valid_statuses = ["todo", "in-progress", "done"]
                if status not in valid_statuses:
                    print(f"خطأ: الحالة يجب أن تكون واحدة من: {', '.join(valid_statuses)}")
                    return False
                
                tasks_to_display = [task for task in tasks_to_display if task["status"] == status]
            
            if not tasks_to_display:
                if status:
                    print(f"لا توجد مهام بحالة '{status}'.")
                else:
                    print("لا توجد مهام.")
                return True
            
            # عرض المهام في جدول منظم
            print("\n" + "="*80)
            if status:
                print(f"المهام بحالة '{status}':")
            else:
                print("جميع المهام:")
            print("="*80)
            print(f"{'ID':<4} {'الحالة':<12} {'العنوان':<30} {'الوصف':<20} {'آخر تحديث':<16}")
            print("-"*80)
            
            for task in tasks_to_display:
                # تقطيع النصوص إذا كانت طويلة
                title = task["title"][:27] + "..." if len(task["title"]) > 27 else task["title"]
                desc = task["description"][:17] + "..." if len(task["description"]) > 17 else task["description"]
                
                # ترميز الألوان للحالات (اختياري)
                status_display = task["status"]
                if task["status"] == "done":
                    status_display = "✅ منتهية"
                elif task["status"] == "in-progress":
                    status_display = "🔄 قيد التنفيذ"
                else:
                    status_display = "📝 مطلوب"
                
                print(f"{task['id']:<4} {status_display:<12} {title:<30} {desc:<20} {task['updated_at'][:16]:<16}")
            
            print("="*80)
            print(f"إجمالي المهام: {len(tasks_to_display)}")
            return True
            
        except Exception as e:
            print(f"حدث خطأ غير متوقع أثناء عرض المهام: {e}")
            return False

    def list_all_tasks(self):
        """عرض جميع المهام"""
        return self.list_tasks()

    def list_done_tasks(self):
        """عرض المهام المنتهية"""
        return self.list_tasks("done")

    def list_in_progress_tasks(self):
        """عرض المهام قيد التنفيذ"""
        return self.list_tasks("in-progress")

    def list_todo_tasks(self):
        """عرض المهام المطلوبة"""
        return self.list_tasks("todo")
    
    

# دوال CLI
def _print_usage():
    """طباعة طريقة الاستخدام"""
    print("""
طريقة الاستخدام:
    python task_tracker.py <command> [arguments]

الأوامر المتاحة:
    add <title> [description]    - إضافة مهمة جديدة
    update <id> [title] [description] - تحديث مهمة
    delete <id>                  - حذف مهمة
    start <id>                   - بدء المهمة (وضع قيد التنفيذ)
    done <id>                    - إنهاء المهمة
    list [status]                - عرض المهام (الكل، todo, in-progress, done)

أمثلة:
    python task_tracker.py add "شراء الحاجيات" "شراء الفواكه والخضروات"
    python task_tracker.py list
    python task_tracker.py list done
    python task_tracker.py start 1
    python task_tracker.py update 1 "شراء المستلزمات"
    python task_tracker.py delete 1
    """)

def _print_help():
    """طباعة رسالة المساعدة التفصيلية"""
    print("""
مدير المهام (Task Tracker) - مساعدة

هذا التطبيق يساعدك على تتبع وإدارة مهامك اليومية.

الحالات المتاحة:
    📝 todo        - المهمة مطلوبة (افتراضي)
    🔄 in-progress - المهمة قيد التنفيذ  
    ✅ done        - المهمة منتهية

تخزين البيانات:
    يتم حفظ البيانات تلقائياً في ملف tasks.json في نفس المجلد

للمساعدة السريعة:
    python task_tracker.py help
    """)

def _handle_add_command(tracker, args):
    """معالجة أمر الإضافة"""
    if len(args) < 3:
        print("خطأ: العنوان مطلوب!")
        print("استخدام: python task_tracker.py add <title> [description]")
        return
    
    title = args[2]
    description = args[3] if len(args) > 3 else ""
    tracker.add_task(title, description)

def _handle_update_command(tracker, args):
    """معالجة أمر التحديث"""
    if len(args) < 3:
        print("خطأ: معرف المهمة مطلوب!")
        print("استخدام: python task_tracker.py update <id> [title] [description]")
        return
    
    task_id = args[2]
    title = args[3] if len(args) > 3 else None
    description = args[4] if len(args) > 4 else None
    
    tracker.update_task(task_id, title, description)

def _handle_delete_command(tracker, args):
    """معالجة أمر الحذف"""
    if len(args) < 3:
        print("خطأ: معرف المهمة مطلوب!")
        print("استخدام: python task_tracker.py delete <id>")
        return
    
    task_id = args[2]
    tracker.delete_task(task_id)

def _handle_start_command(tracker, args):
    """معالجة أمر بدء المهمة"""
    if len(args) < 3:
        print("خطأ: معرف المهمة مطلوب!")
        print("استخدام: python task_tracker.py start <id>")
        return
    
    task_id = args[2]
    tracker.mark_in_progress(task_id)

def _handle_done_command(tracker, args):
    """معالجة أمر إنهاء المهمة"""
    if len(args) < 3:
        print("خطأ: معرف المهمة مطلوب!")
        print("استخدام: python task_tracker.py done <id>")
        return
    
    task_id = args[2]
    tracker.mark_done(task_id)

def _handle_list_command(tracker, args):
    """معالجة أمر العرض"""
    status = None
    if len(args) > 2:
        status = args[2].lower()
        status_mapping = {
            "todo": "todo",
            "pending": "todo",
            "in-progress": "in-progress",
            "progress": "in-progress",
            "started": "in-progress",
            "done": "done",
            "completed": "done",
            "finished": "done"
        }
        status = status_mapping.get(status, status)
    
    tracker.list_tasks(status)

def main():
    """الدالة الرئيسية لمعالجة أوامر CLI"""
    if len(sys.argv) < 2:
        _print_usage()
        return
    
    tracker = TaskTracker()
    command = sys.argv[1].lower()
    
    try:
        if command == "add":
            _handle_add_command(tracker, sys.argv)
        elif command == "update":
            _handle_update_command(tracker, sys.argv)
        elif command == "delete":
            _handle_delete_command(tracker, sys.argv)
        elif command == "start":
            _handle_start_command(tracker, sys.argv)
        elif command == "done":
            _handle_done_command(tracker, sys.argv)
        elif command == "list":
            _handle_list_command(tracker, sys.argv)
        elif command in ["help", "--help", "-h"]:
            _print_help()
        else:
            print(f"خطأ: الأمر '{command}' غير معروف!")
            _print_usage()
    except Exception as e:
        print(f"حدث خطأ غير متوقع: {e}")

if __name__ == "__main__":
    main()
    
    
