class FaultInjectionFramework:
    def __init__(self):
        self.faults = []

    def add_fault(self, fault):
        self.faults.append(fault)

    def inject_fault(self, func):
        def wrapper(*args, **kwargs):
            for fault in self.faults:
                if fault.condition(*args, **kwargs):
                    fault.inject()
            return func(*args, **kwargs)
        return wrapper

class Fault:
    def __init__(self, condition, inject):
        self.condition = condition
        self.inject = inject

def example_condition(a, b):
    return a > b

def example_inject():
    raise Exception('Example fault injected')

framework = FaultInjectionFramework()
framework.add_fault(Fault(example_condition, example_inject))

@framework.inject_fault
def example_function(a, b):
    return a / b

try:
    example_function(1, 2)
except Exception as e:
    print(e)

class NetworkFault:
    def __init__(self, timeout):
        self.timeout = timeout

    def condition(self, *args, **kwargs):
        return True

    def inject(self):
        import time
        time.sleep(self.timeout)

framework.add_fault(NetworkFault(5))

@framework.inject_fault
def example_network_function():
    return 'Example network response'

import time
start_time = time.time()
example_network_function()
print(time.time() - start_time)

class DatabaseFault:
    def __init__(self, error_message):
        self.error_message = error_message

    def condition(self, *args, **kwargs):
        return True

    def inject(self):
        raise Exception(self.error_message)

framework.add_fault(DatabaseFault('Example database fault'))

@framework.inject_fault
def example_database_function():
    return 'Example database response'

try:
    example_database_function()
except Exception as e:
    print(e)

class FileFault:
    def __init__(self, filename):
        self.filename = filename

    def condition(self, *args, **kwargs):
        return True

    def inject(self):
        import os
        os.remove(self.filename)

framework.add_fault(FileFault('example_file.txt'))

@framework.inject_fault
def example_file_function():
    return 'Example file response'

try:
    example_file_function()
except Exception as e:
    print(e)

class MemoryFault:
    def __init__(self, size):
        self.size = size

    def condition(self, *args, **kwargs):
        return True

    def inject(self):
        import random
        data = [random.randint(0, 100) for _ in range(self.size)]

framework.add_fault(MemoryFault(1000000))

@framework.inject_fault
def example_memory_function():
    return 'Example memory response'

try:
    example_memory_function()
except Exception as e:
    print(e)