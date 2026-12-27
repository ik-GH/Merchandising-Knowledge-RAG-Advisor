
def calculate_metrics(response_times, total_requests, failed_requests):
    successful_requests = total_requests - failed_requests

    return {
        "total_requests": total_requests,
        "successful_requests": successful_requests,
        "failed_requests": failed_requests,
        "success_rate": round(
            (successful_requests / total_requests) * 100, 2
        ) if total_requests else 0,
        "failure_rate": round(
            (failed_requests / total_requests) * 100, 2
        ) if total_requests else 0,
        "average_response_time": round(
            sum(response_times) / len(response_times), 2
        ) if response_times else 0,
        "min_response_time": round(min(response_times), 2) if response_times else 0,
        "max_response_time": round(max(response_times), 2) if response_times else 0
    }
