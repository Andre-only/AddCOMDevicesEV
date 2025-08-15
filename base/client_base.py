#!/usr/bin/python
# -*- coding: utf-8 -*-
import os,sys
sys.path.append('E:\\autoWork\\AddDevices\\venv\\Lib\\site-packages')
import time
from email.mime.text import MIMEText
from email.header import Header
import smtplib
import uiautomator2
from base.test_base import TestBase
import setting.driver_setting as driver_setting
import atx
from email.mime.multipart import MIMEMultipart
import traceback

class ClientBase(TestBase):

    # 开始测试前会调用，根据子类对象的setup_init()返回的 attribute 生成相应driver list
    def setUp(self):
        super().setUp()
        self.setup_init()
        # self.drivers = []
        # # 输出attributes设置
        # self.attributes = self.setup_init()
        # self.logger.info(' Driver Setting ')
        # for i, v in self.attributes[0].items():
        #     self.logger.info("%s : %s" % (i, v))
        # self.logger.info(' End Driver Setting ')


        # self.open_uiautomator2()#手机开启uiautomator2服务器
        self.driver0 = uiautomator2.connect(driver_setting.udids[0])
        self.driver0.healthcheck()
        self.driver01 = uiautomator2.connect(driver_setting.udids[1])
        self.driver01.healthcheck()
        ##连接手机,手机的udid放在driver首位
        self.driver1 = atx.connect(driver_setting.udids[0])##连接手机
        self.driver10 = atx.connect(driver_setting.udids[1])  ##连接手机
        # self.session = self.driver1.uiautomator.session(driver_setting.native_attr[0]['appPackage'], attach=True)
        # self.session1 = self.driver10.uiautomator.session(driver_setting.native_attr[1]['appPackage'], attach=True)


    def tearDown(self):
        # self.driver0.app_stop_all()
        super().tearDown()


    def open_uiautomator2(self):##初始化，手机开启uiautomator2服务器
        os.system("python3 -m uiautomator2 init --serial %s" %(driver_setting.udids[0]))

    def get_scrreen(self,s_driver,s_file,s_name):
        #手机截图
        file = s_file + '/' + s_name + str(int(time.time())) + '.png'
        s_driver.screenshot(file)
        return file

    def send_mail(self,run_name):
        smtp_server = "smtp.exmail.qq.com"
        user = ""
        password = ""
        receiver = ['']
        sender = ""
        subject = run_name + '脚本运行结束，请及时关注'
        content = '<html>' + run_name + '脚本运行结束，请及时关注</table></html>'
        msg = MIMEMultipart()
        msg["Subject"] = Header(subject, "utf-8")
        msg["From"] = sender
        msg["To"] = ','.join(receiver)
        msg.attach(MIMEText(content, 'html', 'utf-8'))
        for i in range(3):
            try:
                self.logger.info("开始发邮件")
                smtp = smtplib.SMTP_SSL(smtp_server, 465)
                smtp.helo(smtp_server)
                smtp.ehlo(smtp_server)
                smtp.login(user, password)
                smtp.sendmail(sender, receiver, msg.as_string())
                self.logger.info("邮件发送成功")
                smtp.quit()
                break
            except Exception:
                exc_type, exc_value, exc_traceback = sys.exc_info()
                traceback.print_exception(exc_type, exc_value, exc_traceback)
                self.logger.info("发邮件异常,重发")
                time.sleep(20)