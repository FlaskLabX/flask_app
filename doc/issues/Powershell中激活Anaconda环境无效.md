参考博客：

[解决Win10 PowerShell无法激活Anaconda环境的问题 - Dereen - 博客园 (cnblogs.com)](https://www.cnblogs.com/dereen/p/ps_conda_env.html)

解决方法如下：

- 用Win + X 组合键调出PowerShell 管理员模式；
- 输入命令`conda init powershell`；
- 关闭当前powershell窗口，重新打开一个powershell窗口输入`conda activate 环境名`测试。

CMD 的话只需把上面三步中的powershell 改为cmd.exe 即可。

这时问题应该解决了。



如果不想每次一启动Shell 就自动激活Base 环境

在终端输入`conda config --set auto_activate_base false`，即可。

如果又反悔了，想显示了：

`conda config --set auto_activate_base true`。