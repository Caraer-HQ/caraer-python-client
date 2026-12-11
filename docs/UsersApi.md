# caraer_client.UsersApi

All URIs are relative to *https://v2.api.caraer.com*

Method | HTTP request | Description
------------- | ------------- | -------------
[**get_user_team**](UsersApi.md#get_user_team) | **GET** /api/v2/users/{uuid}/team | Get a user&#39;s team in the current workspace
[**set_user_team**](UsersApi.md#set_user_team) | **PUT** /api/v2/users/{uuid}/team | Assign or unassign a user&#39;s team while preserving individual permissions


# **get_user_team**
> ShowResponseAssignment get_user_team(uuid)

Get a user's team in the current workspace

### Example

* Bearer (Opaque) Authentication (bearerAuth):

```python
import caraer_client
from caraer_client.models.show_response_assignment import ShowResponseAssignment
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
    api_instance = caraer_client.UsersApi(api_client)
    uuid = 'uuid_example' # str | 

    try:
        # Get a user's team in the current workspace
        api_response = api_instance.get_user_team(uuid)
        print("The response of UsersApi->get_user_team:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling UsersApi->get_user_team: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **uuid** | **str**|  | 

### Return type

[**ShowResponseAssignment**](ShowResponseAssignment.md)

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

# **set_user_team**
> ShowResponseAssignment set_user_team(uuid, set_user_team_request)

Assign or unassign a user's team while preserving individual permissions

### Example

* Bearer (Opaque) Authentication (bearerAuth):

```python
import caraer_client
from caraer_client.models.set_user_team_request import SetUserTeamRequest
from caraer_client.models.show_response_assignment import ShowResponseAssignment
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
    api_instance = caraer_client.UsersApi(api_client)
    uuid = 'uuid_example' # str | 
    set_user_team_request = caraer_client.SetUserTeamRequest() # SetUserTeamRequest | 

    try:
        # Assign or unassign a user's team while preserving individual permissions
        api_response = api_instance.set_user_team(uuid, set_user_team_request)
        print("The response of UsersApi->set_user_team:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling UsersApi->set_user_team: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **uuid** | **str**|  | 
 **set_user_team_request** | [**SetUserTeamRequest**](SetUserTeamRequest.md)|  | 

### Return type

[**ShowResponseAssignment**](ShowResponseAssignment.md)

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

