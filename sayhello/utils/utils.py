try:
    from urlparse import urlparse, urljoin
except ImportError:
    from urllib.parse import urlparse, urljoin

import PIL
from PIL import Image
from flask import current_app, request, url_for, redirect, flash
from itsdangerous import BadSignature, SignatureExpired
from itsdangerous import TimedJSONWebSignatureSerializer as Serializer
from typing import *
import yaml

from sayhello.extensions import db
from sayhello.Model import User
from sayhello.config import Operations

def is_safe_url(target: str) -> str:
    """
    判断给定的URL是否安全，即是否在同一域名下。
    
    Args:
        target (str): 需要判断的URL地址。
    
    Returns:
        bool: 如果给定的URL地址与当前请求的域名相同，并且URL协议为'http'或'https'，则返回True；
              否则返回False。
    
    """
    ref_url = urlparse(request.host_url)
    test_url = urlparse(urljoin(request.host_url, target))
    return test_url.scheme in ('http', 'https') and ref_url.netloc == test_url.netloc


def redirect_back(default: str = 'index', **kwargs: Any) -> Tuple[str, int]:
    """
    根据'next'参数或referrer进行重定向，或者默认重定向到指定的视图函数。
    
    Args:
        default (str, optional): 默认的重定向目标视图函数名. Defaults to 'index'.
        **kwargs: 传递给默认视图函数的关键字参数.
    
    Returns:
        Tuple[str, int]: 重定向的URL和HTTP状态码，通常为('重定向URL', 302)
        
    注意：redirect函数实际上返回的是一个Response对象，但为了简化类型提示，
    我们在这里使用Tuple[str, int]来代表重定向的URL和状态码。
    在实际调用时，redirect函数会处理这些并返回一个Response对象。
    """
    # 依次尝试从'next'参数和referrer中获取重定向目标
    for target in request.args.get('next'), request.referrer:
        if not target:
            continue
        if is_safe_url(target):
            return redirect(target)
    # 如果没有合适的重定向目标，则重定向到默认的视图函数
    return redirect(url_for(default, **kwargs))

def generate_token(user, operation, expire_in=None, **kwargs):
    s = Serializer(current_app.config['SECRET_KEY'], expire_in)

    data = {'id': user.id, 'operation': operation}
    data.update(**kwargs)
    return s.dumps(data)


def validate_token(user, token, operation, new_password=None):
    s = Serializer(current_app.config['SECRET_KEY'])

    try:
        data = s.loads(token)
    except (SignatureExpired, BadSignature):
        return False

    if operation != data.get('operation') or user.id != data.get('id'):
        return False

    if operation == Operations.CONFIRM:
        user.confirmed = True
    elif operation == Operations.RESET_PASSWORD:
        user.set_password(new_password)
    elif operation == Operations.CHANGE_EMAIL:
        new_email = data.get('new_email')
        if new_email is None:
            return False
        if User.query.filter_by(email=new_email).first() is not None:
            return False
        user.email = new_email
    else:
        return False

    db.session.commit()
    return True














def read_yaml(yaml_file_path):
    with open(yaml_file_path, 'rb') as f:
        content = f.read()
    data = yaml.safe_load(content)
    return data
