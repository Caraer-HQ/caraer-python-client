# caraer_client.CMSV2TransferApi

All URIs are relative to *https://v2.api.caraer.com*

Method | HTTP request | Description
------------- | ------------- | -------------
[**attach**](CMSV2TransferApi.md#attach) | **POST** /api/v2/company/{companyUuid}/cms-transfer/attach | Attach a project, link Caraer-HQ/caraer-web, write its v2 environment, and deploy
[**build_policy**](CMSV2TransferApi.md#build_policy) | **GET** /api/v2/company/{companyUuid}/cms-transfer/build-policy | Read the automatic website build policy for this company
[**cutover**](CMSV2TransferApi.md#cutover) | **POST** /api/v2/company/{companyUuid}/cms-transfer/cutover | Switch to CMS v2. Pass expectedDeploymentId to reuse the verified production alias without rebuilding.
[**retire_v1**](CMSV2TransferApi.md#retire_v1) | **POST** /api/v2/company/{companyUuid}/cms-transfer/retire-v1 | End rollback support and detach legacy CMS fields. Keeps both projects, records and values.
[**rollback**](CMSV2TransferApi.md#rollback) | **POST** /api/v2/company/{companyUuid}/cms-transfer/rollback | Restore v1 routing and the saved Page trait versions
[**set_build_policy**](CMSV2TransferApi.md#set_build_policy) | **PUT** /api/v2/company/{companyUuid}/cms-transfer/build-policy | Set the automatic website build policy for this company
[**status**](CMSV2TransferApi.md#status) | **GET** /api/v2/company/{companyUuid}/cms-transfer | Transfer status for one company


# **attach**
> ShowResponseCompanyDTO attach(company_uuid, request_body)

Attach a project, link Caraer-HQ/caraer-web, write its v2 environment, and deploy

### Example

* Bearer (Opaque) Authentication (bearerAuth):

```python
import caraer_client
from caraer_client.models.show_response_company_dto import ShowResponseCompanyDTO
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
    api_instance = caraer_client.CMSV2TransferApi(api_client)
    company_uuid = 'company_uuid_example' # str | 
    request_body = {'key': 'request_body_example'} # Dict[str, str] | 

    try:
        # Attach a project, link Caraer-HQ/caraer-web, write its v2 environment, and deploy
        api_response = api_instance.attach(company_uuid, request_body)
        print("The response of CMSV2TransferApi->attach:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CMSV2TransferApi->attach: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **company_uuid** | **str**|  | 
 **request_body** | [**Dict[str, str]**](str.md)|  | 

### Return type

[**ShowResponseCompanyDTO**](ShowResponseCompanyDTO.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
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

# **build_policy**
> ShowResponseBuildPolicy build_policy(company_uuid)

Read the automatic website build policy for this company

### Example

* Bearer (Opaque) Authentication (bearerAuth):

```python
import caraer_client
from caraer_client.models.show_response_build_policy import ShowResponseBuildPolicy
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
    api_instance = caraer_client.CMSV2TransferApi(api_client)
    company_uuid = 'company_uuid_example' # str | 

    try:
        # Read the automatic website build policy for this company
        api_response = api_instance.build_policy(company_uuid)
        print("The response of CMSV2TransferApi->build_policy:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CMSV2TransferApi->build_policy: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **company_uuid** | **str**|  | 

### Return type

[**ShowResponseBuildPolicy**](ShowResponseBuildPolicy.md)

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

# **cutover**
> ShowResponseCompanyDTO cutover(company_uuid, cutover_request=cutover_request)

Switch to CMS v2. Pass expectedDeploymentId to reuse the verified production alias without rebuilding.

### Example

* Bearer (Opaque) Authentication (bearerAuth):

```python
import caraer_client
from caraer_client.models.cutover_request import CutoverRequest
from caraer_client.models.show_response_company_dto import ShowResponseCompanyDTO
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
    api_instance = caraer_client.CMSV2TransferApi(api_client)
    company_uuid = 'company_uuid_example' # str | 
    cutover_request = caraer_client.CutoverRequest() # CutoverRequest |  (optional)

    try:
        # Switch to CMS v2. Pass expectedDeploymentId to reuse the verified production alias without rebuilding.
        api_response = api_instance.cutover(company_uuid, cutover_request=cutover_request)
        print("The response of CMSV2TransferApi->cutover:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CMSV2TransferApi->cutover: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **company_uuid** | **str**|  | 
 **cutover_request** | [**CutoverRequest**](CutoverRequest.md)|  | [optional] 

### Return type

[**ShowResponseCompanyDTO**](ShowResponseCompanyDTO.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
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

# **retire_v1**
> ShowResponseBoolean retire_v1(company_uuid, retirement_request)

End rollback support and detach legacy CMS fields. Keeps both projects, records and values.

### Example

* Bearer (Opaque) Authentication (bearerAuth):

```python
import caraer_client
from caraer_client.models.retirement_request import RetirementRequest
from caraer_client.models.show_response_boolean import ShowResponseBoolean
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
    api_instance = caraer_client.CMSV2TransferApi(api_client)
    company_uuid = 'company_uuid_example' # str | 
    retirement_request = caraer_client.RetirementRequest() # RetirementRequest | 

    try:
        # End rollback support and detach legacy CMS fields. Keeps both projects, records and values.
        api_response = api_instance.retire_v1(company_uuid, retirement_request)
        print("The response of CMSV2TransferApi->retire_v1:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CMSV2TransferApi->retire_v1: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **company_uuid** | **str**|  | 
 **retirement_request** | [**RetirementRequest**](RetirementRequest.md)|  | 

### Return type

[**ShowResponseBoolean**](ShowResponseBoolean.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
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

# **rollback**
> ShowResponseCompanyDTO rollback(company_uuid)

Restore v1 routing and the saved Page trait versions

### Example

* Bearer (Opaque) Authentication (bearerAuth):

```python
import caraer_client
from caraer_client.models.show_response_company_dto import ShowResponseCompanyDTO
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
    api_instance = caraer_client.CMSV2TransferApi(api_client)
    company_uuid = 'company_uuid_example' # str | 

    try:
        # Restore v1 routing and the saved Page trait versions
        api_response = api_instance.rollback(company_uuid)
        print("The response of CMSV2TransferApi->rollback:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CMSV2TransferApi->rollback: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **company_uuid** | **str**|  | 

### Return type

[**ShowResponseCompanyDTO**](ShowResponseCompanyDTO.md)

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

# **set_build_policy**
> ShowResponseBuildPolicy set_build_policy(company_uuid, build_policy)

Set the automatic website build policy for this company

### Example

* Bearer (Opaque) Authentication (bearerAuth):

```python
import caraer_client
from caraer_client.models.build_policy import BuildPolicy
from caraer_client.models.show_response_build_policy import ShowResponseBuildPolicy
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
    api_instance = caraer_client.CMSV2TransferApi(api_client)
    company_uuid = 'company_uuid_example' # str | 
    build_policy = caraer_client.BuildPolicy() # BuildPolicy | 

    try:
        # Set the automatic website build policy for this company
        api_response = api_instance.set_build_policy(company_uuid, build_policy)
        print("The response of CMSV2TransferApi->set_build_policy:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CMSV2TransferApi->set_build_policy: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **company_uuid** | **str**|  | 
 **build_policy** | [**BuildPolicy**](BuildPolicy.md)|  | 

### Return type

[**ShowResponseBuildPolicy**](ShowResponseBuildPolicy.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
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

# **status**
> ShowResponseMapStringObject status(company_uuid)

Transfer status for one company

### Example

* Bearer (Opaque) Authentication (bearerAuth):

```python
import caraer_client
from caraer_client.models.show_response_map_string_object import ShowResponseMapStringObject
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
    api_instance = caraer_client.CMSV2TransferApi(api_client)
    company_uuid = 'company_uuid_example' # str | 

    try:
        # Transfer status for one company
        api_response = api_instance.status(company_uuid)
        print("The response of CMSV2TransferApi->status:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling CMSV2TransferApi->status: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **company_uuid** | **str**|  | 

### Return type

[**ShowResponseMapStringObject**](ShowResponseMapStringObject.md)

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

