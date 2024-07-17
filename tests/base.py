# -*- coding: utf-8 -*-
"""
"""
import unittest

from flask import abort

from sayhello import app, db
from sayhello.models import Message
from sayhello.commands import forge, initdb


class BaseTestCase(unittest.TestCase):

    def setUp(self):
        app = create_app('testing')
        # app.config.update(
        #     TESTING=True,
        #     WTF_CSRF_ENABLED=False,
        #     SQLALCHEMY_DATABASE_URI='sqlite:///:memory:'
        # )

        self.client = app.test_client()
        self.runner = app.test_cli_runner()

        db.create_all()

    def tearDown(self):
        db.session.remove()
        db.drop_all()

    # def login(self, username=None, password=None):
    #     if username is None and password is None:
    #         username = 'grey'
    #         password = '123'

    #     return self.client.post(url_for('auth.login'), data=dict(
    #         username=username,
    #         password=password
    #     ), follow_redirects=True)

    # def logout(self):
    #     return self.client.get(url_for('auth.logout'), follow_redirects=True)



if __name__ == '__main__':
    unittest.main()
