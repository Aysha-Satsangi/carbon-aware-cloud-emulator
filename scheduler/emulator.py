class Emulator:

    def __init__(self, forecast, cost, latency, capacity):

        self.forecast = forecast
        self.cost_df = cost
        self.latency_df = latency
        self.capacity_df = capacity

        # capacity dictionary
        self.capacity = dict(zip(
            capacity["region"],
            capacity["capacity"]
        ))

        self.regions = list(self.capacity.keys())

        # track running jobs
        self.running_jobs = {r: [] for r in self.regions}


    def carbon(self, region, hour):

        row = self.forecast[
            (self.forecast["region"] == region) &
            (self.forecast["hour"] == hour)
        ]

        return float(row["carbon_norm_prediction"].iloc[0])


    def cost_rate(self, region):

        row = self.cost_df[self.cost_df["region"] == region]

        return float(row["price_per_unit_hour"].iloc[0])


    def latency(self, user_region, region):

        row = self.latency_df[
            (self.latency_df["user_region"] == user_region) &
            (self.latency_df["region"] == region)
        ]

        return float(row["latency_ms"].iloc[0])


    def release_finished_jobs(self, region, current_time):

        self.running_jobs[region] = [
            j for j in self.running_jobs[region]
            if j["end"] > current_time
        ]


    def used_capacity(self, region):

        return sum(j["cpu"] for j in self.running_jobs[region])


    def schedule_job(self, region, start_time, cpu, runtime):

        end_time = start_time + runtime

        self.running_jobs[region].append({
            "cpu": cpu,
            "end": end_time
        })