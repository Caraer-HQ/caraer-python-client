# caraer_client.AppBarsApi

All URIs are relative to *https://v2.api.caraer.com*

Method | HTTP request | Description
------------- | ------------- | -------------
[**capabilities1**](AppBarsApi.md#capabilities1) | **POST** /api/v2/app-bars/{appBarUuid}/capabilities | Discover an installed app action capability
[**invoke**](AppBarsApi.md#invoke) | **POST** /api/v2/app-bars/{appBarUuid}/invoke | Invoke a supported installed app action
[**list_app_bars**](AppBarsApi.md#list_app_bars) | **GET** /api/v2/app-bars | List installed app bars for a location
[**trigger_app_bar**](AppBarsApi.md#trigger_app_bar) | **POST** /api/v2/app-bars/{appBarUuid}/trigger | Trigger an action-based app bar


# **capabilities1**
> SuccessResponseObject capabilities1(app_bar_uuid, app_action_request)

Discover an installed app action capability

Checks current installation, visibility, caller scopes and record access before invoking the app-owned capability function.

### Example

* Bearer (Opaque) Authentication (bearerAuth):

```python
import caraer_client
from caraer_client.models.app_action_request import AppActionRequest
from caraer_client.models.success_response_object import SuccessResponseObject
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
    api_instance = caraer_client.AppBarsApi(api_client)
    app_bar_uuid = 'app_bar_uuid_example' # str | 
    app_action_request = caraer_client.AppActionRequest() # AppActionRequest | 

    try:
        # Discover an installed app action capability
        api_response = api_instance.capabilities1(app_bar_uuid, app_action_request)
        print("The response of AppBarsApi->capabilities1:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AppBarsApi->capabilities1: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **app_bar_uuid** | **str**|  | 
 **app_action_request** | [**AppActionRequest**](AppActionRequest.md)|  | 

### Return type

[**SuccessResponseObject**](SuccessResponseObject.md)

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

# **invoke**
> SuccessResponseObject invoke(app_bar_uuid, app_action_request)

Invoke a supported installed app action

Rechecks capabilities and caller permissions. requestId must be a stable UUID retained across retries; the app deduplicates external effects.

### Example

* Bearer (Opaque) Authentication (bearerAuth):

```python
import caraer_client
from caraer_client.models.app_action_request import AppActionRequest
from caraer_client.models.success_response_object import SuccessResponseObject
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
    api_instance = caraer_client.AppBarsApi(api_client)
    app_bar_uuid = 'app_bar_uuid_example' # str | 
    app_action_request = caraer_client.AppActionRequest() # AppActionRequest | 

    try:
        # Invoke a supported installed app action
        api_response = api_instance.invoke(app_bar_uuid, app_action_request)
        print("The response of AppBarsApi->invoke:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AppBarsApi->invoke: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **app_bar_uuid** | **str**|  | 
 **app_action_request** | [**AppActionRequest**](AppActionRequest.md)|  | 

### Return type

[**SuccessResponseObject**](SuccessResponseObject.md)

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

# **list_app_bars**
> ShowResponseListInstalledAppBarDTO list_app_bars(location, object=object, record_uuid=record_uuid, view_id=view_id, trait=trait, suite=suite, navigation_placement=navigation_placement)

List installed app bars for a location

Returns all app bars from installed apps for the authenticated user's company at the given location.

### Example

* Bearer (Opaque) Authentication (bearerAuth):

```python
import caraer_client
from caraer_client.models.show_response_list_installed_app_bar_dto import ShowResponseListInstalledAppBarDTO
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
    api_instance = caraer_client.AppBarsApi(api_client)
    location = 'location_example' # str | App bar location
    object = 'object_example' # str | Object name in context (optional)
    record_uuid = 'record_uuid_example' # str | Record UUID in context (optional)
    view_id = 'view_id_example' # str | View ID in context (optional)
    trait = 'trait_example' # str | Trait name in context (optional)
    suite = 'suite_example' # str | Suite selected in the UI. A tool bar is included when this suite is saved on the bar. (optional)
    navigation_placement = 'navigation_placement_example' # str | TOOL_BAR placement. Omitted means legacy SUITE; SETTINGS is suite-independent. (optional)

    try:
        # List installed app bars for a location
        api_response = api_instance.list_app_bars(location, object=object, record_uuid=record_uuid, view_id=view_id, trait=trait, suite=suite, navigation_placement=navigation_placement)
        print("The response of AppBarsApi->list_app_bars:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AppBarsApi->list_app_bars: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **location** | **str**| App bar location | 
 **object** | **str**| Object name in context | [optional] 
 **record_uuid** | **str**| Record UUID in context | [optional] 
 **view_id** | **str**| View ID in context | [optional] 
 **trait** | **str**| Trait name in context | [optional] 
 **suite** | **str**| Suite selected in the UI. A tool bar is included when this suite is saved on the bar. | [optional] 
 **navigation_placement** | **str**| TOOL_BAR placement. Omitted means legacy SUITE; SETTINGS is suite-independent. | [optional] 

### Return type

[**ShowResponseListInstalledAppBarDTO**](ShowResponseListInstalledAppBarDTO.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | App bars retrieved |  -  |
**400** | Invalid request |  -  |
**401** | Authentication is required or the token is invalid. |  -  |
**403** | The caller is missing a required role or scope. |  -  |
**404** | The requested resource was not found. |  -  |
**500** | An internal server error occurred. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **trigger_app_bar**
> SuccessResponseString trigger_app_bar(app_bar_uuid, app_bar_trigger_request=app_bar_trigger_request)

Trigger an action-based app bar

Fires the app bar webhook with optional settings values and record/view context.

### Example

* Bearer (Opaque) Authentication (bearerAuth):

```python
import caraer_client
from caraer_client.models.app_bar_trigger_request import AppBarTriggerRequest
from caraer_client.models.success_response_string import SuccessResponseString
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
    api_instance = caraer_client.AppBarsApi(api_client)
    app_bar_uuid = 'app_bar_uuid_example' # str | UUID of the app bar to trigger
    app_bar_trigger_request = caraer_client.AppBarTriggerRequest() # AppBarTriggerRequest |  (optional)

    try:
        # Trigger an action-based app bar
        api_response = api_instance.trigger_app_bar(app_bar_uuid, app_bar_trigger_request=app_bar_trigger_request)
        print("The response of AppBarsApi->trigger_app_bar:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AppBarsApi->trigger_app_bar: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **app_bar_uuid** | **str**| UUID of the app bar to trigger | 
 **app_bar_trigger_request** | [**AppBarTriggerRequest**](AppBarTriggerRequest.md)|  | [optional] 

### Return type

[**SuccessResponseString**](SuccessResponseString.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Trigger accepted |  -  |
**400** | Invalid request |  -  |
**404** | App bar not found |  -  |
**401** | Authentication is required or the token is invalid. |  -  |
**403** | The caller is missing a required role or scope. |  -  |
**500** | An internal server error occurred. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

