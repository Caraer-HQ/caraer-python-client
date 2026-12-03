# caraer_client.BulkRecordTasksApi

All URIs are relative to *https://v2.api.caraer.com*

Method | HTTP request | Description
------------- | ------------- | -------------
[**cancel_bulk_task**](BulkRecordTasksApi.md#cancel_bulk_task) | **POST** /api/v2/records/bulk-tasks/{taskId}/cancel | Cancel the unclaimed items of a bulk record task
[**get_bulk_task**](BulkRecordTasksApi.md#get_bulk_task) | **GET** /api/v2/records/bulk-tasks/{taskId} | Get a bulk record task
[**list_bulk_task_results**](BulkRecordTasksApi.md#list_bulk_task_results) | **GET** /api/v2/records/bulk-tasks/{taskId}/results | List the ordered results of a completed bulk record task


# **cancel_bulk_task**
> EnvelopeReceipt cancel_bulk_task(task_id)

Cancel the unclaimed items of a bulk record task

### Example

* Bearer (Opaque) Authentication (bearerAuth):

```python
import caraer_client
from caraer_client.models.envelope_receipt import EnvelopeReceipt
from caraer_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://v2.api.caraer.com
# See configuration.py for a list of all supported configuration parameters.
configuration = caraer_client.Configuration(
    host = "https://v2.api.caraer.com"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization (Opaque): bearerAuth
configuration = caraer_client.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
with caraer_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = caraer_client.BulkRecordTasksApi(api_client)
    task_id = 'task_id_example' # str | 

    try:
        # Cancel the unclaimed items of a bulk record task
        api_response = api_instance.cancel_bulk_task(task_id)
        print("The response of BulkRecordTasksApi->cancel_bulk_task:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling BulkRecordTasksApi->cancel_bulk_task: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **task_id** | **str**|  | 

### Return type

[**EnvelopeReceipt**](EnvelopeReceipt.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**401** | Authentication is required or the token is invalid. |  -  |
**403** | The caller is missing a required role or scope. |  -  |
**404** | The requested resource was not found. |  -  |
**500** | An internal server error occurred. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_bulk_task**
> EnvelopeStatus get_bulk_task(task_id)

Get a bulk record task

### Example

* Bearer (Opaque) Authentication (bearerAuth):

```python
import caraer_client
from caraer_client.models.envelope_status import EnvelopeStatus
from caraer_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://v2.api.caraer.com
# See configuration.py for a list of all supported configuration parameters.
configuration = caraer_client.Configuration(
    host = "https://v2.api.caraer.com"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization (Opaque): bearerAuth
configuration = caraer_client.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
with caraer_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = caraer_client.BulkRecordTasksApi(api_client)
    task_id = 'task_id_example' # str | 

    try:
        # Get a bulk record task
        api_response = api_instance.get_bulk_task(task_id)
        print("The response of BulkRecordTasksApi->get_bulk_task:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling BulkRecordTasksApi->get_bulk_task: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **task_id** | **str**|  | 

### Return type

[**EnvelopeStatus**](EnvelopeStatus.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**401** | Authentication is required or the token is invalid. |  -  |
**403** | The caller is missing a required role or scope. |  -  |
**404** | The requested resource was not found. |  -  |
**500** | An internal server error occurred. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_bulk_task_results**
> EnvelopePage list_bulk_task_results(task_id, cursor=cursor, limit=limit)

List the ordered results of a completed bulk record task

### Example

* Bearer (Opaque) Authentication (bearerAuth):

```python
import caraer_client
from caraer_client.models.envelope_page import EnvelopePage
from caraer_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://v2.api.caraer.com
# See configuration.py for a list of all supported configuration parameters.
configuration = caraer_client.Configuration(
    host = "https://v2.api.caraer.com"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization (Opaque): bearerAuth
configuration = caraer_client.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
with caraer_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = caraer_client.BulkRecordTasksApi(api_client)
    task_id = 'task_id_example' # str | 
    cursor = 0 # int |  (optional) (default to 0)
    limit = 50 # int |  (optional) (default to 50)

    try:
        # List the ordered results of a completed bulk record task
        api_response = api_instance.list_bulk_task_results(task_id, cursor=cursor, limit=limit)
        print("The response of BulkRecordTasksApi->list_bulk_task_results:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling BulkRecordTasksApi->list_bulk_task_results: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **task_id** | **str**|  | 
 **cursor** | **int**|  | [optional] [default to 0]
 **limit** | **int**|  | [optional] [default to 50]

### Return type

[**EnvelopePage**](EnvelopePage.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**401** | Authentication is required or the token is invalid. |  -  |
**403** | The caller is missing a required role or scope. |  -  |
**404** | The requested resource was not found. |  -  |
**500** | An internal server error occurred. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

