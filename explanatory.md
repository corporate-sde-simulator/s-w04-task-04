# Beginner Explanatory Guide: FINSERV-4153: Investigate scheduled jobs running at wrong times

> **Task Type**: Service Task  
> **Domain/Focus**: Python fundamentals, Job Scheduling, Error Handling

---

## 1. The Goal (In-Depth Beginner Explanation)

### The Core Problem
The task at hand involves investigating and fixing issues related to scheduled jobs within a software application. Scheduled jobs are automated tasks that run at specific times, and in this case, they are not executing as intended. For example, a reconciliation job that is supposed to run at midnight (00:00 UTC) is consistently running an hour earlier at 11:00 PM (23:00 UTC). This misalignment can lead to significant operational issues, such as data inconsistencies and missed deadlines for critical processes.

Additionally, there are problems with the retry mechanism for failed jobs. When a job fails, it is expected to retry after a certain delay, following an exponential backoff strategy (where the wait time doubles after each failure). However, the current implementation does not respect this delay, causing jobs to retry immediately instead of waiting. This can overwhelm the system and lead to further failures. Fixing these issues is crucial for maintaining the reliability and efficiency of the application, ensuring that jobs run at the correct times and that failures are handled gracefully.

### Jargon Buster (Key Terms Explained)
* **Scheduled Jobs**: These are automated tasks that are set to run at specific times or intervals. For example, a job might be scheduled to run every day at midnight to perform data reconciliation. If these jobs do not run at the expected times, it can disrupt business operations.

* **Exponential Backoff**: This is a strategy used in network communications and job scheduling where the wait time between retries increases exponentially after each failure. For instance, if a job fails, it might wait 1 second before the first retry, 2 seconds before the second retry, 4 seconds before the third, and so on. This approach helps to reduce the load on the system and gives it time to recover.

* **Retry Mechanism**: This refers to the logic implemented to attempt a failed operation again after a certain condition is met (like a timeout or failure). A well-implemented retry mechanism can help ensure that transient errors do not lead to permanent failures.

* **Max Retries**: This is a limit set on how many times a job should be retried after it fails. If a job exceeds this limit, it should be moved to a failed queue for further investigation. This prevents endless retry loops and helps in managing system resources effectively.

### Expected Outcome
After implementing the necessary fixes, the system should behave as follows:

**Before Fix:**
- Scheduled jobs run at incorrect times (e.g., midnight job runs at 11 PM).
- Failed jobs retry immediately without any delay.
- Jobs that exceed the maximum retry limit do not get moved to a failed queue.

**After Fix:**
- Scheduled jobs run at the correct times as intended.
- Failed jobs retry with the correct exponential backoff strategy (1s, 2s, 4s, 8s).
- Jobs that exceed the maximum retry limit are properly moved to a failed queue for further analysis.

---

## 2. Related Coding Concepts & Syntax (50% Theory, 50% Practice)

### Concept 1: Job Scheduling
#### 📘 Theoretical Overview (50%)
Job scheduling is a fundamental concept in software engineering that involves executing tasks at predetermined times or intervals. It is essential for automating repetitive tasks, such as data backups, report generation, or system maintenance. Without job scheduling, these tasks would require manual intervention, leading to inefficiencies and potential human errors.

In Python, job scheduling can be implemented using various libraries, such as `schedule` or `APScheduler`. These libraries allow developers to define jobs and specify when they should run, making it easier to manage automated tasks. If job scheduling is not implemented correctly, it can lead to tasks running at the wrong times, as seen in this case.

#### 💻 Syntax & Practical Examples (50%)
* **Language Syntax**:
  ```python
  from apscheduler.schedulers.background import BackgroundScheduler

  def my_job():
      print("Job is running!")

  scheduler = BackgroundScheduler()
  scheduler.add_job(my_job, 'cron', hour=0)  # Schedule job to run at midnight
  scheduler.start()
  ```

* **Real-World Application**:
  In this example, we import the `BackgroundScheduler` from the `APScheduler` library. We define a function `my_job` that prints a message. We then create a scheduler instance and add our job to run at midnight every day using a cron expression. Finally, we start the scheduler to begin executing jobs.

### Concept 2: Error Handling and Retry Logic
#### 📘 Theoretical Overview (50%)
Error handling is a critical aspect of software development that ensures applications can gracefully manage unexpected situations, such as failed operations or exceptions. In the context of job scheduling, implementing a robust retry mechanism is vital for maintaining system reliability. When a job fails, it should not simply stop; instead, it should attempt to recover by retrying the operation after a specified delay.

The retry logic often involves setting a maximum number of retries and using strategies like exponential backoff to determine the wait time between retries. This approach helps to prevent overwhelming the system with repeated attempts and allows time for transient issues to resolve.

#### 💻 Syntax & Practical Examples (50%)
* **Language Syntax**:
  ```python
  import time

  def retry_with_backoff(func, max_retries):
      retries = 0
      while retries < max_retries:
          try:
              return func()  # Attempt to execute the function
          except Exception as e:
              wait_time = 2 ** retries  # Exponential backoff
              time.sleep(wait_time)  # Wait before retrying
              retries += 1
      raise Exception("Max retries exceeded")
  ```

* **Real-World Application**:
  In this example, we define a function `retry_with_backoff` that takes another function `func` and a maximum number of retries. It attempts to execute `func`, and if it raises an exception, it waits for an exponentially increasing amount of time before retrying. If the maximum number of retries is exceeded, it raises an exception.

---

## 3. Step-by-Step Logic & Walkthrough

1. **Step 1: Locate and Analyze the Target File**
   * Navigate to the `s-w04-task-04` folder and open the `jobScheduler.py` and `retryPolicy.py` files. These files contain the core logic for job scheduling and retry mechanisms.
   * Focus on the `process` method in both classes, as this is where the input data is handled and where the bugs are likely present.

2. **Step 2: Input Verification & Validation**
   * Check for edge cases in the input data. For instance, ensure that the input is not `None` or empty, as this could lead to errors during processing. The current implementation already handles this by returning `None` if `input_data` is falsy.

3. **Step 3: Core Implementation / Modification**
   * In the `jobScheduler.py`, modify the logic in the `process` method to ensure that jobs are scheduled correctly. This may involve adjusting the time calculations or ensuring that the correct timezone is applied.
   * In the `retryPolicy.py`, implement the exponential backoff logic in the `process` method. Ensure that the retry mechanism respects the maximum retry limit and moves failed jobs to a designated queue.

4. **Step 4: Output Verification & Testing**
   * After making the changes, run the test suite using `pytest` to verify that all tests pass. This will ensure that the modifications did not introduce new bugs and that the existing functionality works as expected.

---

## 4. Detailed Walkthrough of Test Cases

### Test Case 1: Standard / Success Case
* **Description**: This test checks if the job scheduler processes valid input correctly.
* **Inputs**:
  ```json
  {
      "key": "val"
  }
  ```
* **Step-by-Step Execution Trace**:
  1. The input value `{"key": "val"}` is received by the `process` method of `JobScheduler`.
  2. The method checks that the input is not `None`, which evaluates to true.
  3. The job is processed, and the `_transform` method is called, returning the input data unchanged.
  4. The final result is returned, confirming that the job was processed successfully.
* **Expected Output**: The output should be `{"key": "val"}`.

### Test Case 2: Edge Case / Validation Fail
* **Description**: This test checks how the job scheduler handles a `None` input.
* **Inputs**:
  ```json
  null
  ```
* **Step-by-Step Execution Trace**:
  1. The input value `None` is received by the `process` method of `JobScheduler`.
  2. The method checks that the input is not `None`, which evaluates to false.
  3. The execution is halted early, and the method returns `None` without processing further.
* **Expected Output**: The output should be `None`, indicating that no processing occurred due to invalid input.