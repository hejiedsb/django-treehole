# djBoard Django 项目

这是一个基于Django的留言板项目。

## 环境配置

### 使用Conda环境

1. **创建conda环境**：
   ```bash
   conda env create -f environment.yml
   ```

2. **激活环境**：
   ```bash
   conda activate djBoard
   ```

3. **更新环境**（如果已存在）：
   ```bash
   conda env update -f environment.yml
   ```

### 使用pip（替代方案）

如果你不使用conda，可以使用pip安装依赖：

```bash
# 创建虚拟环境
python -m venv venv

# 激活虚拟环境
source venv/bin/activate  # Linux/Mac
# 或
venv\Scripts\activate     # Windows

# 安装依赖
pip install -r requirements-django.txt
```

## 项目设置

1. **运行数据库迁移**：
   ```bash
   python manage.py migrate
   ```

2. **创建超级用户**（可选）：
   ```bash
   python manage.py createsuperuser
   ```

3. **启动开发服务器**：
   ```bash
   python manage.py runserver
   ```

## 项目结构

```
djBoard/
├── environment.yml          # Conda环境配置
├── requirements-django.txt  # Django专用依赖
├── .condarc                # Conda配置文件
├── manage.py               # Django管理脚本
├── db.sqlite3             # SQLite数据库
├── mysite/                # 项目配置
│   ├── settings.py        # Django设置
│   ├── urls.py           # URL配置
│   └── ...
└── board/                 # 留言板应用
    ├── models.py         # 数据模型
    ├── views.py          # 视图
    ├── urls.py           # URL配置
    ├── templates/        # 模板文件
    └── migrations/       # 数据库迁移文件
```

## 模型说明

- **Question**: 问题模型，包含问题文本和发布日期
- **Choice**: 选择模型，关联到问题，包含选择文本和投票数
- **Member**: 成员模型，包含姓名信息

## 开发建议

1. 在修改模型后，记得运行 `python manage.py makemigrations` 和 `python manage.py migrate`
2. 使用Django Admin来管理数据：访问 `/admin/`
3. 开发时保持DEBUG=True，生产环境记得设置为False
