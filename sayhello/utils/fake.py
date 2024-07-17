import os
import random

from PIL import Image
from faker import Faker
from flask import current_app
from sqlalchemy.exc import IntegrityError

from sayhello.extensions import db
from sayhello.Model import User, Message

fake = Faker()


def fake_admin():
    admin = User(name='Grey Li',
                 username='greyli',
                 email='admin@helloflask.com',
                 bio=fake.sentence(),
                 website='http://greyli.com',
                 confirmed=True)
    admin.set_password('helloflask')
    db.session.add(admin)
    db.session.commit()


def fake_user(count=10):
    for i in range(count):
        user = User(name=fake.name(),
                    confirmed=True,
                    username=fake.user_name(),
                    bio=fake.sentence(),
                    location=fake.city(),
                    website=fake.url(),
                    member_since=fake.date_this_decade(),
                    email=fake.email())
        user.set_password('123456')
        db.session.add(user)
        try:
            db.session.commit()
        except IntegrityError:
            db.session.rollback()

def fake_message(count=50):
    # 循环 count 次，生成假消息
    for i in range(count):
        message = Message(
            # 生成随机姓名
            name=fake.name(),
            # 生成随机句子
            body=fake.sentence(),
            # 生成今年内的随机日期时间
            timestamp=fake.date_time_this_year()
        )
        # 将生成的假消息添加到数据库会话中
        db.session.add(message)

    # 提交数据库会话，将假消息保存到数据库中
    db.session.commit()