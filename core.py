import numpy as np
import matplotlib.pyplot as plt

def dec_to_time(time_dec):
    return np.rint(time_dec*60).astype(int)

def print_times(name, minutes_array):
    print(name)
    for m in minutes_array:
        h = int(m) // 60
        mm = int(m) % 60
        print(f"{h:02d}:{mm:02d}", end = " ")
    print("\n")
    
def queue_statistics(waiting, service):
    print("Statistical information")
    return {"Average waiting time [minutes]":waiting.mean(),
            "Maximum waiting time [minutes]":waiting.max(),
            "Average service time [minutes]":service.mean(),
            "Maximum service time [minutes]":service.max()}

def validate(arrive_time, start_service, end_service, service_time, waiting_time):
    if len(arrive_time) == 0:
        raise ValueError("arrive_time jest puste")
    if not (len(arrive_time) == len(start_service) == len(end_service) == len(service_time) == len(waiting_time)):
        raise ValueError("Tablice mają różne długości")
    if (waiting_time < 0).any():
        raise ValueError("Wystąpił ujemny czas oczekiwania")
    if (end_service < start_service).any():
        raise ValueError("end_service < start_service")
    return True


class QueueResult:
    def __init__(self, arrive_time, waiting_time, start_service, service_time, end_service):
        self.arrive_time = np.asarray(arrive_time)
        self.waiting_time = np.asarray(waiting_time)
        self.start_service = np.asarray(start_service)
        self.service_time = np.asarray(service_time)
        self.end_service = np.asarray(end_service)

    @property
    def stats(self):
        return queue_statistics(self.waiting_time, self.service_time)

    def validate(self):
        return validate(self.arrive_time, self.start_service, self.end_service, self.service_time, self.waiting_time)
    
    def print_all_data(self):
        print_times("arrive_time:", self.arrive_time)
        print_times("waiting_time:", self.waiting_time)
        print_times("start_service:", self.start_service)
        print_times("service_time:", self.service_time)
        print_times("end_service:", self.end_service)


def simulation(av_service_time = 0.32, std_service_time = 0.06, no_windows = 3):

    no_customers = int(np.clip(np.random.poisson(70), 60, 80))
    arrive_time = np.round(np.sort(9 + 8*np.random.rand(no_customers)), 2)
    service_time = np.random.normal(av_service_time, std_service_time, size=no_customers)

    while (service_time < 0).any():
        mask = service_time < 0
        service_time[mask] = np.random.normal(av_service_time, std_service_time, mask.sum())
    service_time = np.round(service_time, 2)

    waiting_time = np.zeros(no_customers)
    end_service = np.zeros(no_customers)
    start_service = np.zeros(no_customers)
    windows_free_at = np.full(no_windows, 9.)

    for i in range(no_customers):
        start_service[i] = np.maximum(windows_free_at[windows_free_at.argmin()], arrive_time[i])
        end_service[i] = start_service[i] + service_time[i]
        waiting_time[i] = start_service[i] - arrive_time[i]
        windows_free_at[windows_free_at.argmin()] = end_service[i]
    
    arrive_time = dec_to_time(arrive_time)
    waiting_time = dec_to_time(waiting_time)
    start_service = dec_to_time(start_service)
    service_time = dec_to_time(service_time)
    end_service = dec_to_time(end_service)

    result = QueueResult(arrive_time, waiting_time, start_service, service_time, end_service)
    return result

def plot_histograms(result, bins=20):
    waiting = result.waiting_time
    service = result.service_time

    plt.figure()
    plt.hist(waiting, bins=bins)
    plt.title(f"Waiting histogram")
    plt.xlabel("Waiting time [minutes]")
    plt.ylabel("Count")
    plt.grid(True, alpha=0.3)

    plt.figure()
    plt.hist(service, bins=bins)
    plt.title(f"Service histogram")
    plt.xlabel("Service time [minutes]")
    plt.ylabel("Count")
    plt.grid(True, alpha=0.3)

    plt.show()
