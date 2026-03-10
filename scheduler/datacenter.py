class Datacenter:

    def __init__(self, region, capacity):

        self.region = region
        self.capacity = capacity
        self.running_jobs = []

    def cleanup(self, current_time):

        self.running_jobs = [
            job for job in self.running_jobs
            if job["end_time"] > current_time
        ]

    def available_capacity(self, current_time):

        self.cleanup(current_time)

        used = sum(j["compute_units"] for j in self.running_jobs)

        return self.capacity - used

    def schedule(self, job, start_time):

        end_time = start_time + job["runtime"]

        self.running_jobs.append({
            "end_time": end_time,
            "compute_units": job["compute_units"]
        })