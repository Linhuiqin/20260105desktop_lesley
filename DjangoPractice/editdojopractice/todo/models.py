from django.db import models
#创建一个特殊类型的类,代表我们数据库中的每个待办事项
class TodoItem(models.Model):
    content=models.TextField()
