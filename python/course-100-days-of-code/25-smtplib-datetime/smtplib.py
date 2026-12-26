import smtplib

my_email = 'fictional_mailbox@gmail.com'
password = 'placeholder'

with smtplib.SMTP('smtp.gmail.com') as conn:
    conn.starttls()
    conn.login(
        user=my_email,
        password=password
    )
    conn.sendmail(
        from_addr=my_email,
        to_addrs='receiver@gmail.com',
        msg='Hello'
    )
