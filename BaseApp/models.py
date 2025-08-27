from django.db import models

class UserModel(models.Model):
    # 性别选择定义
    MAN = 'M'
    WOMAN = 'W'
    OTHER = 'O'
    GENDER_CHOICES = (
        (MAN, '男'),
        (WOMAN, '女'),
        (OTHER, '其他'),
    )
    
    icon = models.URLField(max_length=255, verbose_name='用户头像', blank=True, null=True)
    phone = models.CharField(max_length=11, unique=True, verbose_name='手机号')  # 手机号通常为11位且唯一
    nickname = models.CharField(max_length=255, verbose_name='用户昵称')
    gender = models.CharField(
        max_length=1,                     # 添加max_length参数
        choices=GENDER_CHOICES,           # 添加choices参数
        default=MAN,                      # 设置默认值
        verbose_name='性别',
        blank=True                        # 允许为空
    )
    
    # 添加时间戳字段，用于记录创建和更新时间
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='更新时间')
    
    class Meta:
        verbose_name = '用户'
        verbose_name_plural = verbose_name
    
    def __str__(self):
        return self.nickname