使用 pipenv 会自动使用系统默认的python版本，跟一些包的环境有所冲突，因此需要降版本的python，之前一直用conda来管理虚拟环境，但是没法自动更新依赖文件，pipenv能自动更新，因此尝试使用pipenv。

[pyenv-win/pyenv-win: pyenv for Windows. pyenv is a simple python version management tool. It lets you easily switch between multiple versions of Python. It's simple, unobtrusive, and follows the UNIX tradition of single-purpose tools that do one thing well. (github.com)](https://github.com/pyenv-win/pyenv-win#readme)

##### pyenv-win安装

打开 [pyenv-win下载地址](https://github.com/pyenv-win/pyenv-win#readme) ，点击Code，然后再点击Download ZIP进行下载压缩包：

![img](https://img-blog.csdnimg.cn/direct/013ff7aa07714672896c60c4e3aa5d5f.png)

将pyenv-win压缩包解压到不带中文的目录下，并将文件夹名称重命名为pyenv：

![img](https://img-blog.csdnimg.cn/direct/ed38df5909ce45f98fdb946d40df84f6.png)

打开文件夹找到bin目录，并将文件夹路径进行复制：

![img](https://img-blog.csdnimg.cn/direct/d6d712e5de3940c59fa88d80e7d5aeba.png)

##### 配置环境变量

电脑搜索框输入 “高级系统设置”，打开后点击环境变量：

![img](https://img-blog.csdnimg.cn/direct/9c5876b581bf46ae8565bdc464b44d8f.png)

在系统变量中点击新建，然后将 PYENV 添加到系统变量中，并配置上面复制的目录，点击确认：

![img](https://img-blog.csdnimg.cn/direct/ce7d52ee9c0f40318d8aad2b25ec5801.png)

在系统变量中找到Path这个变量，双击打开，将下面这两行路径加进去，然后点击确定，点击完里面的确定再点击环境变量的确定

```
%PYENV%\bin 
%PYENV%\shims
12
```

![img](https://img-blog.csdnimg.cn/direct/97ede6d7f0424d9380f7976796427d29.png)



命令：

```
commands  -------------列出所有可用的pyenv命令
duplicate   -------------创建一个重复的python环境
local        --------------设置或显示特定于本地应用程序的Python版本
global     --------------设置或显示全局Python版本
shell        --------------设置或显示特定于shell的Python版本
install      --------------Python构建安装Python版本
uninstall    -------------卸载特定的Python版本
update      -------------更新缓存的版本数据库
rehash      -------------重新安装pyenv垫片（安装可执行文件后运行此操作）
vname       -------------显示当前的Python版本
version      -------------显示当前Python版本及其来源
version-name ----------------显示当前的Python版本
versions    -----------------列出pyenv可用的所有Python版本
exec        -----------------通过首先准备路径来运行可执行文件，以便选定的Python
which       -------------- 显示可执行文件的完整路径
whence     ---------------------列出包含给定可执行文件的所有Python版本
```



教程：[python多环境管理工具——pyenv-win安装与使用教程_windows pyenv-CSDN博客](https://blog.csdn.net/2301_82000445/article/details/135767677)