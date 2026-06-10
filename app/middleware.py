import os
from django.conf import settings

class MetricsMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response
        self.total_requests = 0
        self.status_2xx = 0
        self.status_4xx = 0
        self.status_5xx = 0

    def __call__(self, request):
        response = self.get_response(request)

        # Игнорируем админку и стили, чтобы они не спамили в статистику
        if request.path.startswith('/admin/') or request.path.startswith('/static/'):
            return response

        self.total_requests += 1
        status = response.status_code

        if 200 <= status < 300:
            self.status_2xx += 1
        elif 400 <= status < 500:
            self.status_4xx += 1
        elif 500 <= status < 600:
            self.status_5xx += 1

        # Запись статистики в корень проекта в файл metrics.log
        log_path = os.path.join(settings.BASE_DIR, 'metrics.log')
        with open(log_path, 'w', encoding='utf-8') as f:
            f.write("=== METRICS ===\n")
            f.write(f"Total requests: {self.total_requests}\n")
            f.write(f"2xx: {self.status_2xx}\n")
            f.write(f"4xx: {self.status_4xx}\n")
            f.write(f"5xx: {self.status_5xx}\n")
            f.write("===============\n")

        return response