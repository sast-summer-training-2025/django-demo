from django.db import models

# Create your models here.
class Article(models.Model):
    id = models.BigAutoField(primary_key=True, verbose_name="文章ID")
    # 标题：字符串类型，最大长度50，不允许为空
    title = models.CharField(max_length=50, verbose_name="文章标题")
    # 内容：文本类型（无长度限制）
    content = models.TextField(verbose_name="文章内容")
    # 发布时间：日期时间类型，自动设置为创建时的时间
    publish_time = models.DateTimeField(auto_now_add=True, verbose_name="发布时间")
    # 阅读量：整数类型，默认0
    read_count = models.IntegerField(default=0, verbose_name="阅读量")
    

    def __str__(self):
        return self.title

    class Meta:
        # 模型元数据（非字段信息）
        db_table = "article"  # 自定义表名（默认表名为“app名_类名小写”，如blog_article）
        ordering = ["-publish_time"]
        verbose_name = "文章"
        verbose_name_plural = "文章列表"


class Comment(models.Model):
    # 评论内容：文本类型（无长度限制）
    content = models.TextField(verbose_name="评论内容")
    # 评论时间：日期时间类型，自动设置为创建时的时间
    create_time = models.DateTimeField(auto_now_add=True, verbose_name="评论时间")
    # 关联文章：外键类型，关联Article模型，级联删除（删除文章时，评论也会删除）
    article = models.ForeignKey(Article, on_delete=models.CASCADE, verbose_name="关联文章")
    # 评论人：字符串类型，最大长度30，不允许为空
    author = models.CharField(max_length=30, verbose_name="评论人")

    def __str__(self):
        return self.author + ": " + self.content[:20]  # 只显示前20个字符，避免过长
    
    class Meta:
        db_table = "comment"
        ordering = ["create_time"]  # 默认排序：按评论时间升序（最早的在前）
        verbose_name = "评论"
        verbose_name_plural = "评论列表"

class Tag(models.Model):
    # 标签名称：字符串类型，最大长度20，不允许为空
    name = models.CharField(max_length=20, verbose_name="标签名称")
    # 关联文章：多对多关系
    articles = models.ManyToManyField(Article, verbose_name="关联文章", related_name="tags")

    def __str__(self):
        return self.name

    class Meta:
        db_table = "tag"
        verbose_name = "标签" 
        verbose_name_plural = "标签列表"