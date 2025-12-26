import psutil

def check_cpu_threshold():
    user_cpu = int(input("Enter the user cpu :"))
    current_cpu = psutil.cpu_percent(interval=1)
    print("current cpu %",current_cpu)
    if current_cpu > user_cpu:
        print("send cpu alert email....")
    else:
        print("cpu is in safe state...")
        
check_cpu_threshold()