# Tên dự án: freeGPU 

            Mô tả dự án: None 

            Các file trong dự án: ['freeGPU/main.py', 'freeGPU/backends/base.py', 'freeGPU/backends/colab.py', 'freeGPU/backends/exceptions.py', 'freeGPU/backends/kaggle.py', 'freeGPU/backends/local.py', 'freeGPU/backends/manager.py', 'freeGPU/backends/schemas.py', 'freeGPU/backends/__init__.py', 'freeGPU/core/enums.py', 'freeGPU/core/job_manager.py', 'freeGPU/core/state_machine.py', 'freeGPU/core/__init__.py', 'freeGPU/core/lifecycle/event_handler.py', 'freeGPU/core/lifecycle/orchestrator.py', 'freeGPU/core/lifecycle/policies.py', 'freeGPU/core/lifecycle/validator.py', 'freeGPU/core/lifecycle/__init__.py', 'freeGPU/core/orchestration/enums.py', 'freeGPU/core/orchestration/result.py', 'freeGPU/core/orchestration/__init__.py', 'freeGPU/database/base.py', 'freeGPU/database/connection.py', 'freeGPU/database/init_db.py', 'freeGPU/database/models.py', 'freeGPU/database/__init__.py'] 

            Chỉ đọc: False 
## Tên file: freeGPU/main.py 

            Mô tả file: Điểm vào để tải cấu hình và hiển thị thông tin ứng dụng. 

            Các class trong file: [] 

            Các hàm lẻ trong file: ['load_config', 'main'] 

            Chỉ đọc: False 
#### Tên hàm: load_config 

                Decorator: [] 

                Mô tả hàm: Tải cấu hình từ file config.yaml.

Args:
    Không có.

Returns:
    dict: Dữ liệu cấu hình được nạp từ YAML. 

                Chỉ đọc: False 
#### Tên hàm: main 

                Decorator: [] 

                Mô tả hàm: Đọc cấu hình và in các thông tin khởi động chính.

Args:
    Không có.

Returns:
    None: Hàm chỉ ghi thông tin ra màn hình. 

                Chỉ đọc: False 
## Tên file: freeGPU/backends/base.py 

            Mô tả file: Định nghĩa giao diện trừu tượng cho các adapter backend. 

            Các class trong file: ['BackendAdapter'] 

            Các hàm lẻ trong file: [] 

            Chỉ đọc: False 
### Tên Lớp: BackendAdapter 

            Mô tả lớp: Abstract interface cho các backend.

Mỗi backend cụ thể phải triển khai đầy đủ
các phương thức được định nghĩa tại đây. 

            Các lớp được lớp này thừa kế: ['ABC'] 

            Các hàm trong lớp này: ['backend_name', 'submit', 'get_status', 'cancel'] 

            Chỉ đọc: False 
#### Tên hàm: backend_name 

                Decorator: ['property', 'abstractmethod'] 

                Mô tả hàm: Trả về loại backend mà adapter quản lý.

Args:
    Không có.

Returns:
    BackendType: Loại backend được adapter hỗ trợ. 

                Chỉ đọc: False 
#### Tên hàm: submit 

                Decorator: ['abstractmethod'] 

                Mô tả hàm: Gửi yêu cầu thực thi Job đến backend.

Args:
    request (SubmissionRequest): Yêu cầu thực thi cần gửi.

Returns:
    SubmissionResult: Kết quả tiếp nhận yêu cầu. 

                Chỉ đọc: False 
#### Tên hàm: get_status 

                Decorator: ['abstractmethod'] 

                Mô tả hàm: Truy vấn trạng thái thực thi trên backend.

Args:
    backend_job_id (str): ID tác vụ trên backend.
    session_id (str | None): ID phiên thực thi, nếu backend yêu cầu.

Returns:
    BackendStatusResult: Trạng thái thực thi hiện tại. 

                Chỉ đọc: False 
#### Tên hàm: cancel 

                Decorator: ['abstractmethod'] 

                Mô tả hàm: Gửi yêu cầu hủy tác vụ trên backend.

Args:
    backend_job_id (str): ID tác vụ trên backend.
    session_id (str | None): ID phiên thực thi, nếu backend yêu cầu.

Returns:
    CancellationResult: Kết quả yêu cầu hủy. 

                Chỉ đọc: False 
## Tên file: freeGPU/backends/colab.py 

            Mô tả file: Triển khai adapter backend Colab. 

            Các class trong file: [] 

            Các hàm lẻ trong file: [] 

            Chỉ đọc: False 
## Tên file: freeGPU/backends/exceptions.py 

            Mô tả file: Các exception dùng để báo lỗi registry backend. 

            Các class trong file: ['BackendError', 'BackendNotRegisteredError', 'BackendAlreadyRegisteredError'] 

            Các hàm lẻ trong file: [] 

            Chỉ đọc: False 
### Tên Lớp: BackendError 

            Mô tả lớp: Lỗi cơ sở của hệ thống backend. 

            Các lớp được lớp này thừa kế: ['Exception'] 

            Các hàm trong lớp này: [] 

            Chỉ đọc: False 
### Tên Lớp: BackendNotRegisteredError 

            Mô tả lớp: Lỗi khi backend cần truy xuất chưa được đăng ký. 

            Các lớp được lớp này thừa kế: ['BackendError'] 

            Các hàm trong lớp này: [] 

            Chỉ đọc: False 
### Tên Lớp: BackendAlreadyRegisteredError 

            Mô tả lớp: Lỗi khi backend đã tồn tại trong registry. 

            Các lớp được lớp này thừa kế: ['BackendError'] 

            Các hàm trong lớp này: [] 

            Chỉ đọc: False 
## Tên file: freeGPU/backends/kaggle.py 

            Mô tả file: Triển khai adapter backend Kaggle. 

            Các class trong file: [] 

            Các hàm lẻ trong file: [] 

            Chỉ đọc: False 
## Tên file: freeGPU/backends/local.py 

            Mô tả file: Triển khai adapter backend chạy cục bộ. 

            Các class trong file: [] 

            Các hàm lẻ trong file: [] 

            Chỉ đọc: False 
## Tên file: freeGPU/backends/manager.py 

            Mô tả file: Lựa chọn backend phù hợp và chuyển tiếp thao tác đến adapter. 

            Các class trong file: ['BackendManager'] 

            Các hàm lẻ trong file: [] 

            Chỉ đọc: False 
### Tên Lớp: BackendManager 

            Mô tả lớp: Quản lý registry và điều phối các thao tác backend. 

            Các lớp được lớp này thừa kế: [] 

            Các hàm trong lớp này: ['__init__', 'register_backend', 'get_backend', 'submit', 'get_status', 'cancel', 'get_registered_backends'] 

            Chỉ đọc: False 
#### Tên hàm: __init__ 

                Decorator: [] 

                Mô tả hàm: Khởi tạo registry backend rỗng.

Args:
    Không có.

Returns:
    None. 

                Chỉ đọc: False 
#### Tên hàm: register_backend 

                Decorator: [] 

                Mô tả hàm: Đăng ký một BackendAdapter vào registry.

Args:
    adapter (BackendAdapter): Adapter backend cần đăng ký.

Returns:
    None. 

                Chỉ đọc: False 
#### Tên hàm: get_backend 

                Decorator: [] 

                Mô tả hàm: Truy xuất adapter theo loại backend.

Args:
    backend_name (BackendType): Loại backend cần lấy.

Returns:
    BackendAdapter: Adapter đã được đăng ký. 

                Chỉ đọc: False 
#### Tên hàm: submit 

                Decorator: [] 

                Mô tả hàm: Chuyển yêu cầu thực thi đến backend được chọn.

Args:
    backend_name (BackendType): Loại backend xử lý yêu cầu.
    request (SubmissionRequest): Yêu cầu thực thi cần gửi.

Returns:
    SubmissionResult: Kết quả tiếp nhận yêu cầu. 

                Chỉ đọc: False 
#### Tên hàm: get_status 

                Decorator: [] 

                Mô tả hàm: Truy vấn trạng thái thực thi từ backend được chọn.

Args:
    backend_name (BackendType): Loại backend cần truy vấn.
    backend_job_id (str): ID tác vụ trên backend.
    session_id (str | None): ID phiên thực thi, nếu cần.

Returns:
    BackendStatusResult: Trạng thái thực thi hiện tại. 

                Chỉ đọc: False 
#### Tên hàm: cancel 

                Decorator: [] 

                Mô tả hàm: Yêu cầu backend hủy một phiên thực thi.

Args:
    backend_name (BackendType): Loại backend cần gọi.
    backend_job_id (str): ID tác vụ trên backend.
    session_id (str | None): ID phiên thực thi, nếu cần.

Returns:
    CancellationResult: Kết quả yêu cầu hủy. 

                Chỉ đọc: False 
#### Tên hàm: get_registered_backends 

                Decorator: [] 

                Mô tả hàm: Lấy danh sách các backend đã đăng ký.

Returns:
    list[BackendType]: Danh sách backend đã đăng ký. 

                Chỉ đọc: False 
## Tên file: freeGPU/backends/schemas.py 

            Mô tả file: Các enum và dataclass mô tả giao diện dữ liệu của backend. 

            Các class trong file: ['BackendType', 'SubmissionStatus', 'BackendExecutionStatus', 'CancellationStatus', 'SubmissionRequest', 'SubmissionResult', 'BackendStatusResult', 'CancellationResult'] 

            Các hàm lẻ trong file: [] 

            Chỉ đọc: False 
### Tên Lớp: BackendType 

            Mô tả lớp: Các loại backend được hệ thống hỗ trợ. 

            Các lớp được lớp này thừa kế: ['str', 'Enum'] 

            Các hàm trong lớp này: [] 

            Chỉ đọc: False 
### Tên Lớp: SubmissionStatus 

            Mô tả lớp: Trạng thái tiếp nhận một yêu cầu thực thi. 

            Các lớp được lớp này thừa kế: ['str', 'Enum'] 

            Các hàm trong lớp này: [] 

            Chỉ đọc: False 
### Tên Lớp: BackendExecutionStatus 

            Mô tả lớp: Trạng thái thực thi của tác vụ trên backend. 

            Các lớp được lớp này thừa kế: ['str', 'Enum'] 

            Các hàm trong lớp này: [] 

            Chỉ đọc: False 
### Tên Lớp: CancellationStatus 

            Mô tả lớp: Trạng thái xử lý yêu cầu hủy tác vụ. 

            Các lớp được lớp này thừa kế: ['str', 'Enum'] 

            Các hàm trong lớp này: [] 

            Chỉ đọc: False 
### Tên Lớp: SubmissionRequest 

            Mô tả lớp: Dữ liệu cần thiết để gửi một yêu cầu thực thi. 

            Các lớp được lớp này thừa kế: [] 

            Các hàm trong lớp này: [] 

            Chỉ đọc: False 
### Tên Lớp: SubmissionResult 

            Mô tả lớp: Kết quả tiếp nhận yêu cầu thực thi. 

            Các lớp được lớp này thừa kế: [] 

            Các hàm trong lớp này: ['__post_init__'] 

            Chỉ đọc: False 
#### Tên hàm: __post_init__ 

                Decorator: [] 

                Mô tả hàm: Kiểm tra tính hợp lệ của kết quả tiếp nhận.

Args:
    Không có.

Returns:
    None. 

                Chỉ đọc: False 
### Tên Lớp: BackendStatusResult 

            Mô tả lớp: Trạng thái thực thi của một tác vụ backend. 

            Các lớp được lớp này thừa kế: [] 

            Các hàm trong lớp này: [] 

            Chỉ đọc: False 
### Tên Lớp: CancellationResult 

            Mô tả lớp: Kết quả của yêu cầu hủy tác vụ. 

            Các lớp được lớp này thừa kế: [] 

            Các hàm trong lớp này: [] 

            Chỉ đọc: False 
## Tên file: freeGPU/backends/__init__.py 

            Mô tả file: Các thành phần quản lý và giao tiếp backend. 

            Các class trong file: [] 

            Các hàm lẻ trong file: [] 

            Chỉ đọc: False 
## Tên file: freeGPU/core/enums.py 

            Mô tả file: Các enum trạng thái của job và lần thực thi. 

            Các class trong file: ['JobStatus', 'AttemptStatus'] 

            Các hàm lẻ trong file: [] 

            Chỉ đọc: False 
### Tên Lớp: JobStatus 

            Mô tả lớp: Enumeration of possible job statuses. 

            Các lớp được lớp này thừa kế: ['str', 'Enum'] 

            Các hàm trong lớp này: [] 

            Chỉ đọc: False 
### Tên Lớp: AttemptStatus 

            Mô tả lớp: Enumeration of possible attempt statuses. 

            Các lớp được lớp này thừa kế: ['str', 'Enum'] 

            Các hàm trong lớp này: [] 

            Chỉ đọc: False 
## Tên file: freeGPU/core/job_manager.py 

            Mô tả file: Quản lý job, attempt và các sự kiện tương ứng trong cơ sở dữ liệu. 

            Các class trong file: ['JobManager'] 

            Các hàm lẻ trong file: [] 

            Chỉ đọc: False 
### Tên Lớp: JobManager 

            Mô tả lớp: Cung cấp các thao tác tạo, truy vấn và chuyển trạng thái job. 

            Các lớp được lớp này thừa kế: [] 

            Các hàm trong lớp này: ['__init__', 'create_job', 'get_job', 'get_all_jobs', 'delete_job', 'get_job_attempts', 'add_event', 'get_job_events', 'transition_job', 'transition_attempt', 'start_attempt', 'finish_attempt', 'prepare_attempt'] 

            Chỉ đọc: False 
#### Tên hàm: __init__ 

                Decorator: [] 

                Mô tả hàm: Khởi tạo JobManager.

Args:
    Không có.

Returns:
    None. 

                Chỉ đọc: False 
#### Tên hàm: create_job 

                Decorator: [] 

                Mô tả hàm: Creates a new job with the given name, task type, and config path. The job is initialized with a CREATED status.
Args:
    name (str): The name of the job.
    task_type (str): The type of task the job is associated with.
    config_path (str): The path to the configuration file for the job.
Returns:
    Job: The newly created job object. 

                Chỉ đọc: False 
#### Tên hàm: get_job 

                Decorator: [] 

                Mô tả hàm: Retrieves a job by its ID.
Args:
    id (str): The ID of the job to retrieve.
Returns:
    Job: The job object if found, otherwise None. 

                Chỉ đọc: False 
#### Tên hàm: get_all_jobs 

                Decorator: [] 

                Mô tả hàm: Retrieves all jobs from the database.

Args:
    Không có.

Returns:
    List[Job]: A list of all job objects. 

                Chỉ đọc: False 
#### Tên hàm: delete_job 

                Decorator: [] 

                Mô tả hàm: Deletes a job by its ID.
Args:
    id (str): The ID of the job to delete.
Returns:
    bool: True if the job was deleted successfully, False if the job was not found. 

                Chỉ đọc: False 
#### Tên hàm: get_job_attempts 

                Decorator: [] 

                Mô tả hàm: Retrieves all attempts associated with a specific job.
Args:
    job_id (str): The ID of the job for which to retrieve attempts.
Returns:
    List[JobAttempt]: A list of all attempt objects associated with the specified job. 

                Chỉ đọc: False 
#### Tên hàm: add_event 

                Decorator: [] 

                Mô tả hàm: Adds an event to a specific job.
Args:
    job_id (str): The ID of the job to which the event will be added.
    event_type (str): The type of event to add.
    message (str, optional): An optional message describing the event. Defaults to None.
Returns:
    JobEvent: The newly created event object. 

                Chỉ đọc: False 
#### Tên hàm: get_job_events 

                Decorator: [] 

                Mô tả hàm: Retrieves all events associated with a specific job.
Args:
    job_id (str): The ID of the job for which to retrieve events.
Returns:
    List[JobEvent]: A list of all event objects associated with the specified job. 

                Chỉ đọc: False 
#### Tên hàm: transition_job 

                Decorator: [] 

                Mô tả hàm: Transitions a job to a new status if the transition is valid according to the defined state machine.
Args:
    job_id (str): The ID of the job to transition.
    new_status (JobStatus): The new status to transition the job to.
    event_type (str): The type of event to log for this transition.
    message (str, optional): An optional message describing the transition. Defaults to None.
Returns:
    bool: True if the transition was successful, False if the transition was invalid or the job was not found. 

                Chỉ đọc: False 
#### Tên hàm: transition_attempt 

                Decorator: [] 

                Mô tả hàm: Transitions an attempt to a new status if the transition is valid according to the defined state machine.
Args:
    job_id (str): The ID of the job associated with the attempt.
    attempt_id (str): The ID of the attempt to transition.
    new_status (AttemptStatus): The new status to transition the attempt to.
    event_type (str): The type of event to log for this transition.
    message (str, optional): An optional message describing the transition. Defaults to None.
Returns:
    bool: True if the transition was successful, False if the transition was invalid or the attempt was not found. 

                Chỉ đọc: False 
#### Tên hàm: start_attempt 

                Decorator: [] 

                Mô tả hàm: Starts a new attempt for a job if the job is in QUEUED status and there are no active attempts.
Args:
    job_id (str): The ID of the job for which to start a new attempt.
    backend (str): The backend resource for the attempt.
    session_id (str): The session ID provided by the backend or management system.
    event_type (str): The type of event to log for this attempt creation.
    message (str, optional): An optional message describing the attempt creation. Defaults to None.
Returns:
    JobAttempt: The newly created attempt object if successful, otherwise False. 

                Chỉ đọc: False 
#### Tên hàm: finish_attempt 

                Decorator: [] 

                Mô tả hàm: Transitions an attempt to a final status (COMPLETED, FAILED, INTERRUPTED, CANCELLED) if the transition is valid according to the defined state machine.
Args:
    job_id (str): The ID of the job associated with the attempt.
    attempt_id (str): The ID of the attempt to transition.
    new_status (AttemptStatus): The final status to transition the attempt to.
    event_type (str): The type of event to log for this transition.
    message (str, optional): An optional message describing the transition. Defaults to None.
Returns:
    JobAttempt: The updated attempt object if the transition was successful, otherwise False. 

                Chỉ đọc: False 
#### Tên hàm: prepare_attempt 

                Decorator: [] 

                Mô tả hàm: None 

                Chỉ đọc: False 
## Tên file: freeGPU/core/state_machine.py 

            Mô tả file: Định nghĩa các chuyển trạng thái hợp lệ và kiểm tra chuyển trạng thái. 

            Các class trong file: [] 

            Các hàm lẻ trong file: ['can_transition'] 

            Chỉ đọc: False 
#### Tên hàm: can_transition 

                Decorator: [] 

                Mô tả hàm: Checks if a transition from current_status to new_status is valid according to the provided transitions dictionary.
Args:
    current_status (Enum): The current status of the job or attempt.
    new_status (Enum): The desired new status to transition to.
    transitions (dict): A dictionary defining valid transitions for each status.
Returns:
    bool: True if the transition is valid, False otherwise. 

                Chỉ đọc: False 
## Tên file: freeGPU/core/__init__.py 

            Mô tả file: Các thành phần nghiệp vụ cốt lõi của hệ thống. 

            Các class trong file: [] 

            Các hàm lẻ trong file: [] 

            Chỉ đọc: False 
## Tên file: freeGPU/core/lifecycle/event_handler.py 

            Mô tả file: Chuẩn hóa và phân loại event của backend. 

            Các class trong file: ['BackendEvent'] 

            Các hàm lẻ trong file: [] 

            Chỉ đọc: False 
### Tên Lớp: BackendEvent 

            Mô tả lớp: Dữ liệu sự kiện được backend phát sinh. 

            Các lớp được lớp này thừa kế: [] 

            Các hàm trong lớp này: [] 

            Chỉ đọc: False 
## Tên file: freeGPU/core/lifecycle/orchestrator.py 

            Mô tả file: Điều phối vòng đời job và attempt. 

            Các class trong file: ['Orchestrator'] 

            Các hàm lẻ trong file: [] 

            Chỉ đọc: False 
### Tên Lớp: Orchestrator 

            Mô tả lớp: None 

            Các lớp được lớp này thừa kế: [] 

            Các hàm trong lớp này: ['__init__', '_evaluate_retry', '_select_backend', '_submit_attempt', '_handle_submission_result', 'orchestrate'] 

            Chỉ đọc: False 
#### Tên hàm: __init__ 

                Decorator: [] 

                Mô tả hàm: None 

                Chỉ đọc: False 
#### Tên hàm: _evaluate_retry 

                Decorator: [] 

                Mô tả hàm: None 

                Chỉ đọc: False 
#### Tên hàm: _select_backend 

                Decorator: [] 

                Mô tả hàm: None 

                Chỉ đọc: False 
#### Tên hàm: _submit_attempt 

                Decorator: [] 

                Mô tả hàm: None 

                Chỉ đọc: False 
#### Tên hàm: _handle_submission_result 

                Decorator: [] 

                Mô tả hàm: None 

                Chỉ đọc: False 
#### Tên hàm: orchestrate 

                Decorator: [] 

                Mô tả hàm: None 

                Chỉ đọc: False 
## Tên file: freeGPU/core/lifecycle/policies.py 

            Mô tả file: Chứa các quy tắc quyết định của hệ thống. 

            Các class trong file: ['RetryDecision', 'BackendSelectionDecision', 'RetryPolicy', 'BackendSelectionPolicy'] 

            Các hàm lẻ trong file: [] 

            Chỉ đọc: False 
### Tên Lớp: RetryDecision 

            Mô tả lớp: Quyết định có nên thử lại job và lý do tương ứng. 

            Các lớp được lớp này thừa kế: [] 

            Các hàm trong lớp này: [] 

            Chỉ đọc: False 
### Tên Lớp: BackendSelectionDecision 

            Mô tả lớp: Quyết định backend được chọn và lý do lựa chọn. 

            Các lớp được lớp này thừa kế: [] 

            Các hàm trong lớp này: [] 

            Chỉ đọc: False 
### Tên Lớp: RetryPolicy 

            Mô tả lớp: Quy tắc quyết định có nên thử lại một job hay không. 

            Các lớp được lớp này thừa kế: [] 

            Các hàm trong lớp này: ['__init__', 'should_retry'] 

            Chỉ đọc: False 
#### Tên hàm: __init__ 

                Decorator: [] 

                Mô tả hàm: Khởi tạo chính sách retry.

Args:
    max_retries: Số lần retry tối đa, phải là số nguyên không âm.

Raises:
    TypeError: Nếu ``max_retries`` không phải số nguyên.
    ValueError: Nếu ``max_retries`` là số âm. 

                Chỉ đọc: False 
#### Tên hàm: should_retry 

                Decorator: [] 

                Mô tả hàm: Xác định có nên retry job dựa trên trạng thái job và attempts.

Args:
    job: Job cần xem xét.
    attempts: Danh sách các attempt đã xảy ra theo thứ tự thời gian.

Returns:
    Quyết định retry cùng lý do tương ứng.

Raises:
    TypeError: Nếu ``job`` không phải ``Job`` hoặc ``attempts`` không
        phải danh sách ``JobAttempt`` hợp lệ. 

                Chỉ đọc: False 
### Tên Lớp: BackendSelectionPolicy 

            Mô tả lớp: Quy tắc chọn backend phù hợp cho lần thực thi tiếp theo. 

            Các lớp được lớp này thừa kế: [] 

            Các hàm trong lớp này: ['select_backend'] 

            Chỉ đọc: False 
#### Tên hàm: select_backend 

                Decorator: [] 

                Mô tả hàm: Chọn backend từ danh sách các backend đủ điều kiện.

Args:
    eligible_backends: Danh sách backend đủ điều kiện.
    previous_backend: Backend đã dùng ở lần thực thi trước.
    preferred_backend: Backend được ưu tiên nếu có trong danh sách.

Returns:
    Quyết định backend được chọn cùng lý do lựa chọn.

Raises:
    TypeError: Nếu tham số không có kiểu dữ liệu hợp lệ.
    ValueError: Nếu danh sách chứa backend trùng lặp. 

                Chỉ đọc: False 
## Tên file: freeGPU/core/lifecycle/validator.py 

            Mô tả file: Kiểm tra tính hợp lệ của job trước khi đưa vào quá trình thực thi.

Module này xác thực metadata của job, file cấu hình YAML, schema cấu hình,
notebook Jupyter và các đường dẫn input/output nằm trong workspace được phép. 

            Các class trong file: ['ValidationResult', 'Validator'] 

            Các hàm lẻ trong file: [] 

            Chỉ đọc: False 
### Tên Lớp: ValidationResult 

            Mô tả lớp: Lưu các lỗi và cảnh báo phát hiện khi kiểm tra một job.

Attributes:
    errors: Danh sách các lỗi khiến job không hợp lệ.
    warnings: Danh sách các cảnh báo không chặn quá trình thực thi. 

            Các lớp được lớp này thừa kế: [] 

            Các hàm trong lớp này: ['is_valid'] 

            Chỉ đọc: False 
#### Tên hàm: is_valid 

                Decorator: ['property'] 

                Mô tả hàm: Cho biết job có hợp lệ hay không. 

                Chỉ đọc: False 
### Tên Lớp: Validator 

            Mô tả lớp: Kiểm tra job và các tài nguyên liên quan trong một workspace. 

            Các lớp được lớp này thừa kế: [] 

            Các hàm trong lớp này: ['__init__', '_resolve_workspace_path', '_validate_job_metadata', '_validate_config_file', '_validate_config_schema', '_validate_notebook', '_validate_inputs', '_validate_outputs', 'validate'] 

            Chỉ đọc: False 
#### Tên hàm: __init__ 

                Decorator: [] 

                Mô tả hàm: Khởi tạo validator với thư mục workspace làm giới hạn đường dẫn.

Args:
    workspace_root: Đường dẫn đến thư mục workspace hiện hữu.

Raises:
    TypeError: Khi workspace_root không phải chuỗi.
    ValueError: Khi workspace_root rỗng hoặc không phải thư mục hiện hữu. 

                Chỉ đọc: False 
#### Tên hàm: _resolve_workspace_path 

                Decorator: [] 

                Mô tả hàm: Chuẩn hóa một đường dẫn và đảm bảo nó nằm trong workspace.

Args:
    raw_path: Đường dẫn tuyệt đối hoặc tương đối cần kiểm tra.

Returns:
    Đường dẫn tuyệt đối đã chuẩn hóa khi hợp lệ; ngược lại trả về None. 

                Chỉ đọc: False 
#### Tên hàm: _validate_job_metadata 

                Decorator: [] 

                Mô tả hàm: Kiểm tra loại và các trường metadata bắt buộc của job.

Args:
    job: Job cần kiểm tra.

Returns:
    Danh sách các lỗi metadata phát hiện được. 

                Chỉ đọc: False 
#### Tên hàm: _validate_config_file 

                Decorator: [] 

                Mô tả hàm: Đọc và parse file cấu hình YAML từ workspace.

Args:
    config_path: Đường dẫn đến file cấu hình YAML.

Returns:
    Dữ liệu YAML dạng dictionary cùng danh sách lỗi; dữ liệu là None nếu
    file không thể đọc hoặc nội dung không hợp lệ. 

                Chỉ đọc: False 
#### Tên hàm: _validate_config_schema 

                Decorator: [] 

                Mô tả hàm: Kiểm tra cấu trúc và kiểu dữ liệu của cấu hình job.

Args:
    config: Dữ liệu cấu hình đã được parse từ YAML.

Returns:
    Danh sách các lỗi schema phát hiện được. 

                Chỉ đọc: False 
#### Tên hàm: _validate_notebook 

                Decorator: [] 

                Mô tả hàm: Kiểm tra file notebook Jupyter và cấu trúc tối thiểu của nó.

Args:
    notebook_path: Đường dẫn đến file .ipynb trong workspace.

Returns:
    Danh sách các lỗi notebook phát hiện được. 

                Chỉ đọc: False 
#### Tên hàm: _validate_inputs 

                Decorator: [] 

                Mô tả hàm: Kiểm tra danh sách các file input của job.

Args:
    inputs: Danh sách đường dẫn input trong workspace.

Returns:
    Danh sách các lỗi input phát hiện được. 

                Chỉ đọc: False 
#### Tên hàm: _validate_outputs 

                Decorator: [] 

                Mô tả hàm: Kiểm tra đường dẫn thư mục output của job.

Args:
    output_directory: Đường dẫn thư mục output trong workspace.

Returns:
    Danh sách các lỗi output phát hiện được. 

                Chỉ đọc: False 
#### Tên hàm: validate 

                Decorator: [] 

                Mô tả hàm: Chạy toàn bộ quy trình kiểm tra cho một job.

Args:
    job: Job cần xác thực.

Returns:
    Kết quả chứa các lỗi phát hiện trong metadata, cấu hình, notebook,
    input và output của job. 

                Chỉ đọc: False 
## Tên file: freeGPU/core/lifecycle/__init__.py 

            Mô tả file: Các thành phần quản lý vòng đời job. 

            Các class trong file: [] 

            Các hàm lẻ trong file: [] 

            Chỉ đọc: False 
## Tên file: freeGPU/core/orchestration/enums.py 

            Mô tả file: Các enum trạng thái điều phối job. 

            Các class trong file: ['OrchestrationStatus'] 

            Các hàm lẻ trong file: [] 

            Chỉ đọc: False 
### Tên Lớp: OrchestrationStatus 

            Mô tả lớp: Trạng thái hiện tại của một chu kỳ điều phối. 

            Các lớp được lớp này thừa kế: ['str', 'Enum'] 

            Các hàm trong lớp này: [] 

            Chỉ đọc: False 
## Tên file: freeGPU/core/orchestration/result.py 

            Mô tả file: Mô tả kết quả của một thao tác điều phối. 

            Các class trong file: ['OrchestrationResult'] 

            Các hàm lẻ trong file: [] 

            Chỉ đọc: False 
### Tên Lớp: OrchestrationResult 

            Mô tả lớp: Kết quả điều phối cho một job. 

            Các lớp được lớp này thừa kế: [] 

            Các hàm trong lớp này: [] 

            Chỉ đọc: False 
## Tên file: freeGPU/core/orchestration/__init__.py 

            Mô tả file: Các thành phần điều phối thực thi. 

            Các class trong file: [] 

            Các hàm lẻ trong file: [] 

            Chỉ đọc: False 
## Tên file: freeGPU/database/base.py 

            Mô tả file: Định nghĩa base declarative dùng chung cho các model SQLAlchemy. 

            Các class trong file: ['Base'] 

            Các hàm lẻ trong file: [] 

            Chỉ đọc: False 
### Tên Lớp: Base 

            Mô tả lớp: Base class for all SQLAlchemy models. 

            Các lớp được lớp này thừa kế: ['DeclarativeBase'] 

            Các hàm trong lớp này: [] 

            Chỉ đọc: False 
## Tên file: freeGPU/database/connection.py 

            Mô tả file: Tạo engine SQLite và cung cấp context manager cho session. 

            Các class trong file: [] 

            Các hàm lẻ trong file: ['enable_foreign_keys', 'get_session'] 

            Chỉ đọc: False 
#### Tên hàm: enable_foreign_keys 

                Decorator: [] 

                Mô tả hàm: Bật ràng buộc khóa ngoại cho mỗi kết nối SQLite.

Args:
    dbapi_connection: Kết nối DBAPI được SQLAlchemy tạo.
    connection_record: Bản ghi kết nối do SQLAlchemy cung cấp.

Returns:
    None. 

                Chỉ đọc: False 
#### Tên hàm: get_session 

                Decorator: ['contextmanager'] 

                Mô tả hàm: Cung cấp session SQLAlchemy trong một phạm vi giao dịch.

Args:
    Không có.

Yields:
    Session: Session dùng để thao tác với cơ sở dữ liệu.

Returns:
    Iterator[Session]: Context manager bao gồm commit, rollback và close. 

                Chỉ đọc: False 
## Tên file: freeGPU/database/init_db.py 

            Mô tả file: Khởi tạo schema cơ sở dữ liệu từ các model SQLAlchemy. 

            Các class trong file: [] 

            Các hàm lẻ trong file: ['init_db'] 

            Chỉ đọc: False 
#### Tên hàm: init_db 

                Decorator: [] 

                Mô tả hàm: Tạo các bảng chưa tồn tại trong cơ sở dữ liệu.

Args:
    Không có.

Returns:
    None. 

                Chỉ đọc: False 
## Tên file: freeGPU/database/models.py 

            Mô tả file: Định nghĩa các model SQLAlchemy cho job, attempt và event. 

            Các class trong file: ['Job', 'JobAttempt', 'JobEvent'] 

            Các hàm lẻ trong file: [] 

            Chỉ đọc: False 
### Tên Lớp: Job 

            Mô tả lớp: Represents a job in the system, including its metadata, status, and relationships to attempts and events. 

            Các lớp được lớp này thừa kế: ['Base'] 

            Các hàm trong lớp này: [] 

            Chỉ đọc: False 
### Tên Lớp: JobAttempt 

            Mô tả lớp: Represents an attempt to execute a job, including its status, backend information, and timestamps. 

            Các lớp được lớp này thừa kế: ['Base'] 

            Các hàm trong lớp này: [] 

            Chỉ đọc: False 
### Tên Lớp: JobEvent 

            Mô tả lớp: Represents an event related to a job, including its type, message, and timestamp. 

            Các lớp được lớp này thừa kế: ['Base'] 

            Các hàm trong lớp này: [] 

            Chỉ đọc: False 
## Tên file: freeGPU/database/__init__.py 

            Mô tả file: Các thành phần cấu hình và model cơ sở dữ liệu. 

            Các class trong file: [] 

            Các hàm lẻ trong file: [] 

            Chỉ đọc: False 
