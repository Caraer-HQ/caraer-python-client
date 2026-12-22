# caraer_client.RecordsApi

All URIs are relative to *https://v2.api.caraer.com*

Method | HTTP request | Description
------------- | ------------- | -------------
[**aggregate**](RecordsApi.md#aggregate) | **POST** /api/v2/records/aggregate | Aggregate records for analytics charts
[**aggregate_batch**](RecordsApi.md#aggregate_batch) | **POST** /api/v2/records/aggregate/batch | Batch aggregate records for analytics dashboards
[**archived_objects**](RecordsApi.md#archived_objects) | **GET** /api/v2/records/archived/objects | List objects with visible archived records
[**bulk_delete**](RecordsApi.md#bulk_delete) | **POST** /api/v2/records/{objectName}/bulk-delete | Bulk delete records
[**bulk_edit**](RecordsApi.md#bulk_edit) | **PUT** /api/v2/records/{objectName}/bulk | Bulk create or update records
[**capabilities**](RecordsApi.md#capabilities) | **POST** /api/v2/records/relations/capabilities | Inspect bounded record relation operations
[**conditional_update**](RecordsApi.md#conditional_update) | **PUT** /api/v2/records/{objectName}/{uuid}/conditional | Conditionally update a record
[**create**](RecordsApi.md#create) | **POST** /api/v2/records/{objectName} | Create a new record
[**create_or_update**](RecordsApi.md#create_or_update) | **POST** /api/v2/records/{objectName}/createOrUpdate | Create or update a record
[**create_relation**](RecordsApi.md#create_relation) | **POST** /api/v2/records/relations/{fromUuid}/{relationName}/{toUuid} | Create a relation between records
[**delete**](RecordsApi.md#delete) | **DELETE** /api/v2/records/{uuid} | Delete a record
[**delete_relation**](RecordsApi.md#delete_relation) | **DELETE** /api/v2/records/relations/{fromUuid}/{relationName}/{toUuid} | Delete a relation between records
[**ensure**](RecordsApi.md#ensure) | **PUT** /api/v2/records/relations/{fromUuid}/{relationName}/{toUuid} | Ensure a relation without changing an existing edge
[**extend**](RecordsApi.md#extend) | **POST** /api/v2/records/{uuid}/extend | Extend a record
[**formula_preview**](RecordsApi.md#formula_preview) | **POST** /api/v2/records/{objectName}/{uuid}/formula-preview | Evaluate an unsaved formula against one visible record
[**index**](RecordsApi.md#index) | **POST** /api/v2/records/index | Fetch paginated records
[**index_flow**](RecordsApi.md#index_flow) | **POST** /api/v2/records/index/flow | Fetch records for flow view
[**index_page**](RecordsApi.md#index_page) | **POST** /api/v2/records/index/page | Fetch records for page view
[**index_table**](RecordsApi.md#index_table) | **POST** /api/v2/records/index/table | Fetch records for table view
[**linked_property_targets**](RecordsApi.md#linked_property_targets) | **GET** /api/v2/records/{objectName}/{uuid}/linked-property-targets | Resolve readable record targets for linked properties
[**preview1**](RecordsApi.md#preview1) | **GET** /api/v2/records/{uuid}/previews/{name} | Get record preview
[**property_history**](RecordsApi.md#property_history) | **GET** /api/v2/records/{objectName}/{uuid}/property-history | Read committed property changes for a record
[**property_history_form_submissions**](RecordsApi.md#property_history_form_submissions) | **GET** /api/v2/records/{objectName}/{uuid}/property-history/form-submissions | Read captured form submissions for a record
[**query**](RecordsApi.md#query) | **POST** /api/v2/records/query | Advanced graph-aware record query
[**restore**](RecordsApi.md#restore) | **POST** /api/v2/records/{uuid}/restore | Restore a deleted record
[**search**](RecordsApi.md#search) | **POST** /api/v2/records/search | Search records
[**search_cross_object**](RecordsApi.md#search_cross_object) | **POST** /api/v2/records/search/cross-object | Search records across objects
[**show**](RecordsApi.md#show) | **GET** /api/v2/records/{uuid} | Get record details
[**show_by_object**](RecordsApi.md#show_by_object) | **GET** /api/v2/records/{objectName}/{uuid} | Get record details by object
[**suggest_analytics_widgets**](RecordsApi.md#suggest_analytics_widgets) | **POST** /api/v2/records/analytics/suggest-widgets | Suggest analytics widgets with AI
[**update**](RecordsApi.md#update) | **PUT** /api/v2/records/{objectName}/{uuid} | Update a record
[**update_by_uuid**](RecordsApi.md#update_by_uuid) | **PUT** /api/v2/records/{uuid} | Update a record by UUID
[**update_relation_edge**](RecordsApi.md#update_relation_edge) | **PATCH** /api/v2/records/relations/{fromUuid}/{relationName}/{toUuid} | Update relation edge properties


# **aggregate**
> SuccessResponseAggregateResponse aggregate(aggregate_request)

Aggregate records for analytics charts

Groups Neo4j records by property or time bucket and returns series points with optional drilldown filters.

### Example

* Bearer (Opaque) Authentication (bearerAuth):

```python
import caraer_client
from caraer_client.models.aggregate_request import AggregateRequest
from caraer_client.models.success_response_aggregate_response import SuccessResponseAggregateResponse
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
    api_instance = caraer_client.RecordsApi(api_client)
    aggregate_request = caraer_client.AggregateRequest() # AggregateRequest | 

    try:
        # Aggregate records for analytics charts
        api_response = api_instance.aggregate(aggregate_request)
        print("The response of RecordsApi->aggregate:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling RecordsApi->aggregate: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **aggregate_request** | [**AggregateRequest**](AggregateRequest.md)|  | 

### Return type

[**SuccessResponseAggregateResponse**](SuccessResponseAggregateResponse.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Aggregation completed |  -  |
**400** | Invalid request |  -  |
**401** | Authentication is required or the token is invalid. |  -  |
**403** | The caller is missing a required role or scope. |  -  |
**404** | The requested resource was not found. |  -  |
**500** | An internal server error occurred. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **aggregate_batch**
> SuccessResponseListAggregateResponse aggregate_batch(aggregate_batch_request)

Batch aggregate records for analytics dashboards

Runs multiple aggregation requests for dashboard widgets.

### Example

* Bearer (Opaque) Authentication (bearerAuth):

```python
import caraer_client
from caraer_client.models.aggregate_batch_request import AggregateBatchRequest
from caraer_client.models.success_response_list_aggregate_response import SuccessResponseListAggregateResponse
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
    api_instance = caraer_client.RecordsApi(api_client)
    aggregate_batch_request = caraer_client.AggregateBatchRequest() # AggregateBatchRequest | 

    try:
        # Batch aggregate records for analytics dashboards
        api_response = api_instance.aggregate_batch(aggregate_batch_request)
        print("The response of RecordsApi->aggregate_batch:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling RecordsApi->aggregate_batch: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **aggregate_batch_request** | [**AggregateBatchRequest**](AggregateBatchRequest.md)|  | 

### Return type

[**SuccessResponseListAggregateResponse**](SuccessResponseListAggregateResponse.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Batch aggregation completed |  -  |
**400** | Invalid request |  -  |
**401** | Authentication is required or the token is invalid. |  -  |
**403** | The caller is missing a required role or scope. |  -  |
**404** | The requested resource was not found. |  -  |
**500** | An internal server error occurred. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **archived_objects**
> SuccessResponseListArchivedRecordObjectDTO archived_objects()

List objects with visible archived records

Returns lightweight object metadata in display order. Includes primary and extended object contexts only when they contain an archived record visible under the current user's record permissions and access filters. Uses the selected company's database.

### Example

* Bearer (Opaque) Authentication (bearerAuth):

```python
import caraer_client
from caraer_client.models.success_response_list_archived_record_object_dto import SuccessResponseListArchivedRecordObjectDTO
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
    api_instance = caraer_client.RecordsApi(api_client)

    try:
        # List objects with visible archived records
        api_response = api_instance.archived_objects()
        print("The response of RecordsApi->archived_objects:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling RecordsApi->archived_objects: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

[**SuccessResponseListArchivedRecordObjectDTO**](SuccessResponseListArchivedRecordObjectDTO.md)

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

# **bulk_delete**
> BulkDeleteRecordsResponse bulk_delete(object_name, bulk_delete_records_request)

Bulk delete records

Archives, anonymizes, or permanently deletes multiple records in one request. Returns HTTP 200 when every item succeeds. Returns HTTP 200 with per-record errors when one or more items fail; successful items are still applied and listed in data.uuids.

### Example

* Bearer (Opaque) Authentication (bearerAuth):

```python
import caraer_client
from caraer_client.models.bulk_delete_records_request import BulkDeleteRecordsRequest
from caraer_client.models.bulk_delete_records_response import BulkDeleteRecordsResponse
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
    api_instance = caraer_client.RecordsApi(api_client)
    object_name = 'object_name_example' # str | 
    bulk_delete_records_request = caraer_client.BulkDeleteRecordsRequest() # BulkDeleteRecordsRequest | 

    try:
        # Bulk delete records
        api_response = api_instance.bulk_delete(object_name, bulk_delete_records_request)
        print("The response of RecordsApi->bulk_delete:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling RecordsApi->bulk_delete: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **object_name** | **str**|  | 
 **bulk_delete_records_request** | [**BulkDeleteRecordsRequest**](BulkDeleteRecordsRequest.md)|  | 

### Return type

[**BulkDeleteRecordsResponse**](BulkDeleteRecordsResponse.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Bulk delete completed (possibly with per-record errors) |  -  |
**400** | Invalid request |  -  |
**401** | Authentication is required or the token is invalid. |  -  |
**403** | The caller is missing a required role or scope. |  -  |
**404** | The requested resource was not found. |  -  |
**500** | An internal server error occurred. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **bulk_edit**
> BulkEditRecordsResponse bulk_edit(object_name, bulk_edit_records_request, ignore_errors=ignore_errors)

Bulk create or update records

Synchronous by default. Opt in with execution=async, the exact Accept media type application/vnd.caraer.bulk-task+json, and an Idempotency-Key. The task Location can be polled independently.

### Example

* Bearer (Opaque) Authentication (bearerAuth):

```python
import caraer_client
from caraer_client.models.bulk_edit_records_request import BulkEditRecordsRequest
from caraer_client.models.bulk_edit_records_response import BulkEditRecordsResponse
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
    api_instance = caraer_client.RecordsApi(api_client)
    object_name = 'object_name_example' # str | 
    bulk_edit_records_request = caraer_client.BulkEditRecordsRequest() # BulkEditRecordsRequest | 
    ignore_errors = False # bool | If 'true', allows each save to proceed while ignoring certain non-critical validation errors, when supported. (optional) (default to False)

    try:
        # Bulk create or update records
        api_response = api_instance.bulk_edit(object_name, bulk_edit_records_request, ignore_errors=ignore_errors)
        print("The response of RecordsApi->bulk_edit:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling RecordsApi->bulk_edit: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **object_name** | **str**|  | 
 **bulk_edit_records_request** | [**BulkEditRecordsRequest**](BulkEditRecordsRequest.md)|  | 
 **ignore_errors** | **bool**| If &#39;true&#39;, allows each save to proceed while ignoring certain non-critical validation errors, when supported. | [optional] [default to False]

### Return type

[**BulkEditRecordsResponse**](BulkEditRecordsResponse.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** | All synchronous items succeeded, or an async task was created |  * Location - Original task location on async replay <br>  |
**200** | Synchronous per-item errors, or an idempotent async replay |  * Location - Original task location on async replay <br>  |
**400** | Invalid request |  -  |
**406** | Async media type was not explicitly negotiated |  -  |
**409** | Idempotency key already used for a different command |  -  |
**410** | Original task expired |  -  |
**413** | Async request exceeds the item or byte limit |  -  |
**429** | Company async queue is full |  -  |
**503** | Async admission is unavailable |  -  |
**401** | Authentication is required or the token is invalid. |  -  |
**403** | The caller is missing a required role or scope. |  -  |
**404** | The requested resource was not found. |  -  |
**500** | An internal server error occurred. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **capabilities**
> ShowResponseRelationCapabilities capabilities(relation_capability_request)

Inspect bounded record relation operations

Read-only current eligibility for up to 50 explicit pairs. Uses ordinary record visibility and named-relation scopes; never a mutation grant. Unavailable items disclose no edge state.

### Example

* Bearer (Opaque) Authentication (bearerAuth):

```python
import caraer_client
from caraer_client.models.relation_capability_request import RelationCapabilityRequest
from caraer_client.models.show_response_relation_capabilities import ShowResponseRelationCapabilities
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
    api_instance = caraer_client.RecordsApi(api_client)
    relation_capability_request = caraer_client.RelationCapabilityRequest() # RelationCapabilityRequest | 

    try:
        # Inspect bounded record relation operations
        api_response = api_instance.capabilities(relation_capability_request)
        print("The response of RecordsApi->capabilities:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling RecordsApi->capabilities: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **relation_capability_request** | [**RelationCapabilityRequest**](RelationCapabilityRequest.md)|  | 

### Return type

[**ShowResponseRelationCapabilities**](ShowResponseRelationCapabilities.md)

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

# **conditional_update**
> UpdateResponseObject conditional_update(object_name, uuid, record_dto)

Conditionally update a record

Checks expectedProperties under the record write lock and returns 409 without saving if any value changed. Existing record, row and property permissions remain mandatory.

### Example

* Bearer (Opaque) Authentication (bearerAuth):

```python
import caraer_client
from caraer_client.models.record_dto import RecordDTO
from caraer_client.models.update_response_object import UpdateResponseObject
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
    api_instance = caraer_client.RecordsApi(api_client)
    object_name = 'object_name_example' # str | 
    uuid = 'uuid_example' # str | 
    record_dto = caraer_client.RecordDTO() # RecordDTO | Direct record body or {objectName, record} envelope to update

    try:
        # Conditionally update a record
        api_response = api_instance.conditional_update(object_name, uuid, record_dto)
        print("The response of RecordsApi->conditional_update:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling RecordsApi->conditional_update: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **object_name** | **str**|  | 
 **uuid** | **str**|  | 
 **record_dto** | [**RecordDTO**](RecordDTO.md)| Direct record body or {objectName, record} envelope to update | 

### Return type

[**UpdateResponseObject**](UpdateResponseObject.md)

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

# **create**
> RecordCreateResponse create(object_name, record_dto, parse=parse, ignore_errors=ignore_errors, record_return_format=record_return_format)

Create a new record

Creates a new record for the specified object using the provided RecordDTO data. Returns a CreateResponse with the newly created record. Validation: Record properties are validated according to the property rules defined for the object. Each property may have validation rules such as required, type constraints, character limits, uniqueness, etc.

### Example

* Bearer (Opaque) Authentication (bearerAuth):

```python
import caraer_client
from caraer_client.models.record_create_response import RecordCreateResponse
from caraer_client.models.record_dto import RecordDTO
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
    api_instance = caraer_client.RecordsApi(api_client)
    object_name = 'object_name_example' # str | 
    record_dto = caraer_client.RecordDTO() # RecordDTO | Direct record body or {objectName, record} envelope to create
    parse = 'parse_example' # str | Value presentation mode: omit/false/db for raw stored values; true/human_readable for display strings; structured for rich JSON (e.g. PropertyOption arrays, related records). (optional)
    ignore_errors = False # bool | If 'true', allows the creation to proceed while ignoring certain non-critical validation errors, when supported. (optional) (default to False)
    record_return_format = 'LEGACY' # str | Format of the record to return. LEGACY, USER_FRIENDLY, EXPANDED, MINIMAL. (optional) (default to 'LEGACY')

    try:
        # Create a new record
        api_response = api_instance.create(object_name, record_dto, parse=parse, ignore_errors=ignore_errors, record_return_format=record_return_format)
        print("The response of RecordsApi->create:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling RecordsApi->create: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **object_name** | **str**|  | 
 **record_dto** | [**RecordDTO**](RecordDTO.md)| Direct record body or {objectName, record} envelope to create | 
 **parse** | **str**| Value presentation mode: omit/false/db for raw stored values; true/human_readable for display strings; structured for rich JSON (e.g. PropertyOption arrays, related records). | [optional] 
 **ignore_errors** | **bool**| If &#39;true&#39;, allows the creation to proceed while ignoring certain non-critical validation errors, when supported. | [optional] [default to False]
 **record_return_format** | **str**| Format of the record to return. LEGACY, USER_FRIENDLY, EXPANDED, MINIMAL. | [optional] [default to &#39;LEGACY&#39;]

### Return type

[**RecordCreateResponse**](RecordCreateResponse.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** | Record created successfully |  -  |
**400** | Invalid input data |  -  |
**500** | Internal server error |  -  |
**401** | Authentication is required or the token is invalid. |  -  |
**403** | The caller is missing a required role or scope. |  -  |
**404** | The requested resource was not found. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **create_or_update**
> UpdateResponse create_or_update(object_name, record_dto, parse=parse, ignore_errors=ignore_errors, record_return_format=record_return_format)

Create or update a record

Creates a new record or updates an existing one. Match order: body/path uuid already in the graph, then unique property values. If a matching record exists, it is updated; otherwise, a new record is created. Returns a CreateResponse or UpdateResponse with the record details. Validation: Record properties are validated according to the property rules defined for the object. Each property may have validation rules such as required, type constraints, character limits, uniqueness, etc.

### Example

* Bearer (Opaque) Authentication (bearerAuth):

```python
import caraer_client
from caraer_client.models.record_dto import RecordDTO
from caraer_client.models.update_response import UpdateResponse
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
    api_instance = caraer_client.RecordsApi(api_client)
    object_name = 'object_name_example' # str | 
    record_dto = caraer_client.RecordDTO() # RecordDTO | Direct record body or {objectName, record} envelope. uuid belongs to the record and updates that record when it already exists.
    parse = 'parse_example' # str | Value presentation mode: omit/false/db for raw stored values; true/human_readable for display strings; structured for rich JSON (e.g. PropertyOption arrays, related records). (optional)
    ignore_errors = False # bool |  (optional) (default to False)
    record_return_format = 'LEGACY' # str | Format of the record to return. LEGACY, USER_FRIENDLY, EXPANDED, MINIMAL. (optional) (default to 'LEGACY')

    try:
        # Create or update a record
        api_response = api_instance.create_or_update(object_name, record_dto, parse=parse, ignore_errors=ignore_errors, record_return_format=record_return_format)
        print("The response of RecordsApi->create_or_update:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling RecordsApi->create_or_update: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **object_name** | **str**|  | 
 **record_dto** | [**RecordDTO**](RecordDTO.md)| Direct record body or {objectName, record} envelope. uuid belongs to the record and updates that record when it already exists. | 
 **parse** | **str**| Value presentation mode: omit/false/db for raw stored values; true/human_readable for display strings; structured for rich JSON (e.g. PropertyOption arrays, related records). | [optional] 
 **ignore_errors** | **bool**|  | [optional] [default to False]
 **record_return_format** | **str**| Format of the record to return. LEGACY, USER_FRIENDLY, EXPANDED, MINIMAL. | [optional] [default to &#39;LEGACY&#39;]

### Return type

[**UpdateResponse**](UpdateResponse.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Record updated successfully |  -  |
**201** | Record created successfully |  -  |
**400** | Invalid input data |  -  |
**500** | Internal server error |  -  |
**401** | Authentication is required or the token is invalid. |  -  |
**403** | The caller is missing a required role or scope. |  -  |
**404** | The requested resource was not found. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **create_relation**
> SuccessResponseString create_relation(from_uuid, relation_name, to_uuid, primary=primary, relation_edge_request_dto=relation_edge_request_dto)

Create a relation between records

Creates a relation between two records identified by their UUIDs using the provided relation name.

### Example

* Bearer (Opaque) Authentication (bearerAuth):

```python
import caraer_client
from caraer_client.models.relation_edge_request_dto import RelationEdgeRequestDTO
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
    api_instance = caraer_client.RecordsApi(api_client)
    from_uuid = 'from_uuid_example' # str | 
    relation_name = 'relation_name_example' # str | 
    to_uuid = 'to_uuid_example' # str | 
    primary = None # object | When 'true', marks the created relation as primary. Defaults to 'false'. (optional)
    relation_edge_request_dto = caraer_client.RelationEdgeRequestDTO() # RelationEdgeRequestDTO |  (optional)

    try:
        # Create a relation between records
        api_response = api_instance.create_relation(from_uuid, relation_name, to_uuid, primary=primary, relation_edge_request_dto=relation_edge_request_dto)
        print("The response of RecordsApi->create_relation:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling RecordsApi->create_relation: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **from_uuid** | **str**|  | 
 **relation_name** | **str**|  | 
 **to_uuid** | **str**|  | 
 **primary** | [**object**](.md)| When &#39;true&#39;, marks the created relation as primary. Defaults to &#39;false&#39;. | [optional] 
 **relation_edge_request_dto** | [**RelationEdgeRequestDTO**](RelationEdgeRequestDTO.md)|  | [optional] 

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
**200** | Relation created successfully |  -  |
**404** | One or more entities not found |  -  |
**409** | Incoming relations changed while preparing a primary write |  -  |
**500** | Internal server error |  -  |
**401** | Authentication is required or the token is invalid. |  -  |
**403** | The caller is missing a required role or scope. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **delete**
> SuccessResponseString delete(uuid, mode=mode)

Delete a record

Deletes a record specified by its UUID.

### Example

* Bearer (Opaque) Authentication (bearerAuth):

```python
import caraer_client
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
    api_instance = caraer_client.RecordsApi(api_client)
    uuid = 'uuid_example' # str | 
    mode = 'archive' # str | Controls how the record is removed. Allowed values: 'archive' (soft delete, keep all data), 'anonymize' (remove data but keep relationships), 'delete' (hard delete). Defaults to 'archive'. (optional) (default to 'archive')

    try:
        # Delete a record
        api_response = api_instance.delete(uuid, mode=mode)
        print("The response of RecordsApi->delete:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling RecordsApi->delete: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **uuid** | **str**|  | 
 **mode** | **str**| Controls how the record is removed. Allowed values: &#39;archive&#39; (soft delete, keep all data), &#39;anonymize&#39; (remove data but keep relationships), &#39;delete&#39; (hard delete). Defaults to &#39;archive&#39;. | [optional] [default to &#39;archive&#39;]

### Return type

[**SuccessResponseString**](SuccessResponseString.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Record deleted successfully |  -  |
**404** | Record not found |  -  |
**500** | Internal server error |  -  |
**401** | Authentication is required or the token is invalid. |  -  |
**403** | The caller is missing a required role or scope. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **delete_relation**
> SuccessResponseString delete_relation(from_uuid, relation_name, to_uuid)

Delete a relation between records

Deletes a relation between two records identified by their UUIDs and the relation name.

### Example

* Bearer (Opaque) Authentication (bearerAuth):

```python
import caraer_client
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
    api_instance = caraer_client.RecordsApi(api_client)
    from_uuid = 'from_uuid_example' # str | 
    relation_name = 'relation_name_example' # str | 
    to_uuid = 'to_uuid_example' # str | 

    try:
        # Delete a relation between records
        api_response = api_instance.delete_relation(from_uuid, relation_name, to_uuid)
        print("The response of RecordsApi->delete_relation:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling RecordsApi->delete_relation: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **from_uuid** | **str**|  | 
 **relation_name** | **str**|  | 
 **to_uuid** | **str**|  | 

### Return type

[**SuccessResponseString**](SuccessResponseString.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Relation deleted successfully |  -  |
**404** | One or more entities not found |  -  |
**500** | Internal server error |  -  |
**401** | Authentication is required or the token is invalid. |  -  |
**403** | The caller is missing a required role or scope. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **ensure**
> SuccessResponseEnsureRelationDTO ensure(from_uuid, relation_name, to_uuid)

Ensure a relation without changing an existing edge

Bodyless atomic ensure-link using ordinary record reads, relation normalization, immutability and exact relation-write scopes. Existing edges retain all properties and primary flags. New edges are non-primary. No edge-property/primary settings are accepted by this operation; use the existing POST/PATCH operations to change edge values. Receipt identities echo request endpoints.

### Example

* Bearer (Opaque) Authentication (bearerAuth):

```python
import caraer_client
from caraer_client.models.success_response_ensure_relation_dto import SuccessResponseEnsureRelationDTO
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
    api_instance = caraer_client.RecordsApi(api_client)
    from_uuid = 'from_uuid_example' # str | 
    relation_name = 'relation_name_example' # str | 
    to_uuid = 'to_uuid_example' # str | 

    try:
        # Ensure a relation without changing an existing edge
        api_response = api_instance.ensure(from_uuid, relation_name, to_uuid)
        print("The response of RecordsApi->ensure:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling RecordsApi->ensure: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **from_uuid** | **str**|  | 
 **relation_name** | **str**|  | 
 **to_uuid** | **str**|  | 

### Return type

[**SuccessResponseEnsureRelationDTO**](SuccessResponseEnsureRelationDTO.md)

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

# **extend**
> SuccessResponseObject extend(uuid, extend_record_request, record_return_format=record_return_format, parse=parse)

Extend a record

Extends a record identified by its UUID to one or more objects. You can use this to move a record or add it to another object so it'll be visible in the new object.Returns a SuccessResponse confirming that the record has been extended.

### Example

* Bearer (Opaque) Authentication (bearerAuth):

```python
import caraer_client
from caraer_client.models.extend_record_request import ExtendRecordRequest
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
    api_instance = caraer_client.RecordsApi(api_client)
    uuid = 'uuid_example' # str | 
    extend_record_request = caraer_client.ExtendRecordRequest() # ExtendRecordRequest | 
    record_return_format = 'LEGACY' # str | Format of the record to return. LEGACY, USER_FRIENDLY, EXPANDED, MINIMAL. (optional) (default to 'LEGACY')
    parse = 'parse_example' # str | Value presentation mode: omit/false/db for raw stored values; true/human_readable for display strings; structured for rich JSON (e.g. PropertyOption arrays, related records). (optional)

    try:
        # Extend a record
        api_response = api_instance.extend(uuid, extend_record_request, record_return_format=record_return_format, parse=parse)
        print("The response of RecordsApi->extend:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling RecordsApi->extend: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **uuid** | **str**|  | 
 **extend_record_request** | [**ExtendRecordRequest**](ExtendRecordRequest.md)|  | 
 **record_return_format** | **str**| Format of the record to return. LEGACY, USER_FRIENDLY, EXPANDED, MINIMAL. | [optional] [default to &#39;LEGACY&#39;]
 **parse** | **str**| Value presentation mode: omit/false/db for raw stored values; true/human_readable for display strings; structured for rich JSON (e.g. PropertyOption arrays, related records). | [optional] 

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
**200** | Record extended successfully |  -  |
**404** | Record not found |  -  |
**500** | Internal server error |  -  |
**401** | Authentication is required or the token is invalid. |  -  |
**403** | The caller is missing a required role or scope. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **formula_preview**
> ShowResponseResult formula_preview(object_name, uuid, request_body)

Evaluate an unsaved formula against one visible record

### Example

* Bearer (Opaque) Authentication (bearerAuth):

```python
import caraer_client
from caraer_client.models.show_response_result import ShowResponseResult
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
    api_instance = caraer_client.RecordsApi(api_client)
    object_name = 'object_name_example' # str | 
    uuid = 'uuid_example' # str | 
    request_body = None # Dict[str, Optional[object]] | 

    try:
        # Evaluate an unsaved formula against one visible record
        api_response = api_instance.formula_preview(object_name, uuid, request_body)
        print("The response of RecordsApi->formula_preview:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling RecordsApi->formula_preview: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **object_name** | **str**|  | 
 **uuid** | **str**|  | 
 **request_body** | [**Dict[str, Optional[object]]**](object.md)|  | 

### Return type

[**ShowResponseResult**](ShowResponseResult.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: */*, application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**401** | Authentication is required or the token is invalid. |  -  |
**403** | The caller is missing a required role or scope. |  -  |
**404** | The requested resource was not found. |  -  |
**500** | An internal server error occurred. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **index**
> PaginationResponseObject index(record_pagination_request, parse=parse, archived=archived, related_record_uuid=related_record_uuid, record_return_format=record_return_format)

Fetch paginated records

Retrieves a paginated list of records. If a preview type is specified in the request, returns records formatted for preview; otherwise, returns full record details.

### Example

* Bearer (Opaque) Authentication (bearerAuth):

```python
import caraer_client
from caraer_client.models.pagination_response_object import PaginationResponseObject
from caraer_client.models.record_pagination_request import RecordPaginationRequest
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
    api_instance = caraer_client.RecordsApi(api_client)
    record_pagination_request = caraer_client.RecordPaginationRequest() # RecordPaginationRequest | Pagination request for records
    parse = 'parse_example' # str | Value presentation mode: omit/false/db for raw stored values; true/human_readable for display strings; structured for rich JSON (e.g. PropertyOption arrays, related records). (optional)
    archived = False # bool | When 'true', archived records are returned instead of active records. Defaults to 'false'. (optional) (default to False)
    related_record_uuid = 'related_record_uuid_example' # str | UUID of a record used for relation-aware filtering. If supplied and the request body contains a filter, that filter will be smartened based on this related record. If no filter is supplied, a default filter will be applied that returns all records related in any way (any relation) to this record. (optional)
    record_return_format = 'LEGACY' # str | Format of the records to return. LEGACY, USER_FRIENDLY, EXPANDED, MINIMAL. (optional) (default to 'LEGACY')

    try:
        # Fetch paginated records
        api_response = api_instance.index(record_pagination_request, parse=parse, archived=archived, related_record_uuid=related_record_uuid, record_return_format=record_return_format)
        print("The response of RecordsApi->index:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling RecordsApi->index: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **record_pagination_request** | [**RecordPaginationRequest**](RecordPaginationRequest.md)| Pagination request for records | 
 **parse** | **str**| Value presentation mode: omit/false/db for raw stored values; true/human_readable for display strings; structured for rich JSON (e.g. PropertyOption arrays, related records). | [optional] 
 **archived** | **bool**| When &#39;true&#39;, archived records are returned instead of active records. Defaults to &#39;false&#39;. | [optional] [default to False]
 **related_record_uuid** | **str**| UUID of a record used for relation-aware filtering. If supplied and the request body contains a filter, that filter will be smartened based on this related record. If no filter is supplied, a default filter will be applied that returns all records related in any way (any relation) to this record. | [optional] 
 **record_return_format** | **str**| Format of the records to return. LEGACY, USER_FRIENDLY, EXPANDED, MINIMAL. | [optional] [default to &#39;LEGACY&#39;]

### Return type

[**PaginationResponseObject**](PaginationResponseObject.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Records fetched successfully. data items are preview objects when preview is set, otherwise record payloads shaped by recordReturnFormat. |  -  |
**400** | Invalid pagination request |  -  |
**500** | Internal server error |  -  |
**401** | Authentication is required or the token is invalid. |  -  |
**403** | The caller is missing a required role or scope. |  -  |
**404** | The requested resource was not found. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **index_flow**
> SuccessResponseFlow index_flow(flow_pagination_request, related_record_uuid=related_record_uuid, parse=parse)

Fetch records for flow view

Retrieves a list of records formatted for flow view based on a specific property. If the property is not provided in the request, defaults to the 'status' property of the main object. Returns a SuccessResponse containing the flow records.

### Example

* Bearer (Opaque) Authentication (bearerAuth):

```python
import caraer_client
from caraer_client.models.flow_pagination_request import FlowPaginationRequest
from caraer_client.models.success_response_flow import SuccessResponseFlow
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
    api_instance = caraer_client.RecordsApi(api_client)
    flow_pagination_request = caraer_client.FlowPaginationRequest() # FlowPaginationRequest | Pagination request for flow view
    related_record_uuid = 'related_record_uuid_example' # str | UUID of a record used for relation-aware filtering. If supplied and the request body contains a filter, that filter will be smartened based on this related record. If no filter is supplied, a default filter will be applied that returns all records related in any way (any relation) to this record. (optional)
    parse = 'parse_example' # str | Value presentation mode: omit/false/db for raw stored values; true/human_readable for display strings; structured for rich JSON (e.g. PropertyOption arrays, related records). (optional)

    try:
        # Fetch records for flow view
        api_response = api_instance.index_flow(flow_pagination_request, related_record_uuid=related_record_uuid, parse=parse)
        print("The response of RecordsApi->index_flow:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling RecordsApi->index_flow: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **flow_pagination_request** | [**FlowPaginationRequest**](FlowPaginationRequest.md)| Pagination request for flow view | 
 **related_record_uuid** | **str**| UUID of a record used for relation-aware filtering. If supplied and the request body contains a filter, that filter will be smartened based on this related record. If no filter is supplied, a default filter will be applied that returns all records related in any way (any relation) to this record. | [optional] 
 **parse** | **str**| Value presentation mode: omit/false/db for raw stored values; true/human_readable for display strings; structured for rich JSON (e.g. PropertyOption arrays, related records). | [optional] 

### Return type

[**SuccessResponseFlow**](SuccessResponseFlow.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Records for flow view fetched successfully |  -  |
**400** | Required property not found |  -  |
**500** | Internal server error |  -  |
**401** | Authentication is required or the token is invalid. |  -  |
**403** | The caller is missing a required role or scope. |  -  |
**404** | The requested resource was not found. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **index_page**
> PaginationResponseObject index_page(record_pagination_request, environment=environment, related_record_uuid=related_record_uuid, fields=fields, published_only=published_only, fallback_to_draft_title=fallback_to_draft_title, exclude_template_related=exclude_template_related)

Fetch records for page view

Retrieves a paginated list of webpages for page view. The search query is temporarily removed from the pagination request and passed separately. Returns a PaginationResponse containing WebpageDTO objects.

### Example

* Bearer (Opaque) Authentication (bearerAuth):

```python
import caraer_client
from caraer_client.models.pagination_response_object import PaginationResponseObject
from caraer_client.models.record_pagination_request import RecordPaginationRequest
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
    api_instance = caraer_client.RecordsApi(api_client)
    record_pagination_request = caraer_client.RecordPaginationRequest() # RecordPaginationRequest | Pagination request for page view
    environment = 'staging' # str | Target environment for resolving webpages (for example 'staging' or 'production'). Defaults to 'staging'. (optional) (default to 'staging')
    related_record_uuid = 'related_record_uuid_example' # str | UUID of a record used for relation-aware filtering. If supplied and the request body contains a filter, that filter will be smartened based on this related record. If no filter is supplied, a default filter will be applied that returns all records related in any way (any relation) to this record. (optional)
    fields = 'fields_example' # str | Comma-separated WebpageDTO fields to return (for example: uuid,title). When omitted, the full WebpageDTO is returned. (optional)
    published_only = False # bool | When true, only returns pages published in the selected environment. (optional) (default to False)
    fallback_to_draft_title = False # bool | Display and search the readable draft title for untitled pages in the editor overview. (optional) (default to False)
    exclude_template_related = False # bool | When true, excludes pages whose options mark them as related to a template. (optional) (default to False)

    try:
        # Fetch records for page view
        api_response = api_instance.index_page(record_pagination_request, environment=environment, related_record_uuid=related_record_uuid, fields=fields, published_only=published_only, fallback_to_draft_title=fallback_to_draft_title, exclude_template_related=exclude_template_related)
        print("The response of RecordsApi->index_page:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling RecordsApi->index_page: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **record_pagination_request** | [**RecordPaginationRequest**](RecordPaginationRequest.md)| Pagination request for page view | 
 **environment** | **str**| Target environment for resolving webpages (for example &#39;staging&#39; or &#39;production&#39;). Defaults to &#39;staging&#39;. | [optional] [default to &#39;staging&#39;]
 **related_record_uuid** | **str**| UUID of a record used for relation-aware filtering. If supplied and the request body contains a filter, that filter will be smartened based on this related record. If no filter is supplied, a default filter will be applied that returns all records related in any way (any relation) to this record. | [optional] 
 **fields** | **str**| Comma-separated WebpageDTO fields to return (for example: uuid,title). When omitted, the full WebpageDTO is returned. | [optional] 
 **published_only** | **bool**| When true, only returns pages published in the selected environment. | [optional] [default to False]
 **fallback_to_draft_title** | **bool**| Display and search the readable draft title for untitled pages in the editor overview. | [optional] [default to False]
 **exclude_template_related** | **bool**| When true, excludes pages whose options mark them as related to a template. | [optional] [default to False]

### Return type

[**PaginationResponseObject**](PaginationResponseObject.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Webpages fetched successfully |  -  |
**400** | Invalid pagination request |  -  |
**401** | Authentication is required or the token is invalid. |  -  |
**403** | The caller is missing a required role or scope. |  -  |
**404** | The requested resource was not found. |  -  |
**500** | An internal server error occurred. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **index_table**
> SuccessResponseTable index_table(record_pagination_request, related_record_uuid=related_record_uuid)

Fetch records for table view

Retrieves records formatted for table display. Returns a PaginationResponse containing records formatted for table view.

### Example

* Bearer (Opaque) Authentication (bearerAuth):

```python
import caraer_client
from caraer_client.models.record_pagination_request import RecordPaginationRequest
from caraer_client.models.success_response_table import SuccessResponseTable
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
    api_instance = caraer_client.RecordsApi(api_client)
    record_pagination_request = caraer_client.RecordPaginationRequest() # RecordPaginationRequest | Pagination request for table view
    related_record_uuid = 'related_record_uuid_example' # str | UUID of a record used for relation-aware filtering. If supplied and the request body contains a filter, that filter will be smartened based on this related record. If no filter is supplied, a default filter will be applied that returns all records related in any way (any relation) to this record. (optional)

    try:
        # Fetch records for table view
        api_response = api_instance.index_table(record_pagination_request, related_record_uuid=related_record_uuid)
        print("The response of RecordsApi->index_table:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling RecordsApi->index_table: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **record_pagination_request** | [**RecordPaginationRequest**](RecordPaginationRequest.md)| Pagination request for table view | 
 **related_record_uuid** | **str**| UUID of a record used for relation-aware filtering. If supplied and the request body contains a filter, that filter will be smartened based on this related record. If no filter is supplied, a default filter will be applied that returns all records related in any way (any relation) to this record. | [optional] 

### Return type

[**SuccessResponseTable**](SuccessResponseTable.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Records for table view fetched successfully |  -  |
**400** | Invalid request |  -  |
**401** | Authentication is required or the token is invalid. |  -  |
**403** | The caller is missing a required role or scope. |  -  |
**404** | The requested resource was not found. |  -  |
**500** | An internal server error occurred. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **linked_property_targets**
> ShowResponseMapStringLinkedPropertyTarget linked_property_targets(object_name, uuid)

Resolve readable record targets for linked properties

### Example

* Bearer (Opaque) Authentication (bearerAuth):

```python
import caraer_client
from caraer_client.models.show_response_map_string_linked_property_target import ShowResponseMapStringLinkedPropertyTarget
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
    api_instance = caraer_client.RecordsApi(api_client)
    object_name = 'object_name_example' # str | 
    uuid = 'uuid_example' # str | 

    try:
        # Resolve readable record targets for linked properties
        api_response = api_instance.linked_property_targets(object_name, uuid)
        print("The response of RecordsApi->linked_property_targets:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling RecordsApi->linked_property_targets: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **object_name** | **str**|  | 
 **uuid** | **str**|  | 

### Return type

[**ShowResponseMapStringLinkedPropertyTarget**](ShowResponseMapStringLinkedPropertyTarget.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: */*, application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**401** | Authentication is required or the token is invalid. |  -  |
**403** | The caller is missing a required role or scope. |  -  |
**404** | The requested resource was not found. |  -  |
**500** | An internal server error occurred. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **preview1**
> ShowResponsePreviewDTO preview1(uuid, name, object=object, parse=parse)

Get record preview

Retrieves a preview for a record specified by its UUID and preview name. Returns a ShowResponse containing the preview data.

### Example

* Bearer (Opaque) Authentication (bearerAuth):

```python
import caraer_client
from caraer_client.models.show_response_preview_dto import ShowResponsePreviewDTO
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
    api_instance = caraer_client.RecordsApi(api_client)
    uuid = 'uuid_example' # str | 
    name = 'name_example' # str | 
    object = 'object_example' # str | Optional object name used to resolve the record before building the preview. (optional)
    parse = 'parse_example' # str | Value presentation mode: omit/false/db for raw stored values; true/human_readable for display strings; structured for rich JSON (e.g. PropertyOption arrays, related records). (optional)

    try:
        # Get record preview
        api_response = api_instance.preview1(uuid, name, object=object, parse=parse)
        print("The response of RecordsApi->preview1:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling RecordsApi->preview1: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **uuid** | **str**|  | 
 **name** | **str**|  | 
 **object** | **str**| Optional object name used to resolve the record before building the preview. | [optional] 
 **parse** | **str**| Value presentation mode: omit/false/db for raw stored values; true/human_readable for display strings; structured for rich JSON (e.g. PropertyOption arrays, related records). | [optional] 

### Return type

[**ShowResponsePreviewDTO**](ShowResponsePreviewDTO.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Preview retrieved successfully |  -  |
**404** | Record or preview not found |  -  |
**401** | Authentication is required or the token is invalid. |  -  |
**403** | The caller is missing a required role or scope. |  -  |
**500** | An internal server error occurred. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **property_history**
> ShowResponsePage property_history(object_name, uuid, property_uuid=property_uuid, source=source, var_from=var_from, to=to, cursor=cursor, limit=limit, include_form_submissions=include_form_submissions)

Read committed property changes for a record

### Example

* Bearer (Opaque) Authentication (bearerAuth):

```python
import caraer_client
from caraer_client.models.show_response_page import ShowResponsePage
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
    api_instance = caraer_client.RecordsApi(api_client)
    object_name = 'object_name_example' # str | 
    uuid = 'uuid_example' # str | 
    property_uuid = 'property_uuid_example' # str |  (optional)
    source = 'source_example' # str |  (optional)
    var_from = 56 # int |  (optional)
    to = 56 # int |  (optional)
    cursor = 'cursor_example' # str |  (optional)
    limit = 50 # int |  (optional) (default to 50)
    include_form_submissions = False # bool |  (optional) (default to False)

    try:
        # Read committed property changes for a record
        api_response = api_instance.property_history(object_name, uuid, property_uuid=property_uuid, source=source, var_from=var_from, to=to, cursor=cursor, limit=limit, include_form_submissions=include_form_submissions)
        print("The response of RecordsApi->property_history:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling RecordsApi->property_history: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **object_name** | **str**|  | 
 **uuid** | **str**|  | 
 **property_uuid** | **str**|  | [optional] 
 **source** | **str**|  | [optional] 
 **var_from** | **int**|  | [optional] 
 **to** | **int**|  | [optional] 
 **cursor** | **str**|  | [optional] 
 **limit** | **int**|  | [optional] [default to 50]
 **include_form_submissions** | **bool**|  | [optional] [default to False]

### Return type

[**ShowResponsePage**](ShowResponsePage.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: */*, application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**401** | Authentication is required or the token is invalid. |  -  |
**403** | The caller is missing a required role or scope. |  -  |
**404** | The requested resource was not found. |  -  |
**500** | An internal server error occurred. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **property_history_form_submissions**
> ShowResponsePage property_history_form_submissions(object_name, uuid, var_from=var_from, to=to, before_revision=before_revision, limit=limit)

Read captured form submissions for a record

### Example

* Bearer (Opaque) Authentication (bearerAuth):

```python
import caraer_client
from caraer_client.models.show_response_page import ShowResponsePage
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
    api_instance = caraer_client.RecordsApi(api_client)
    object_name = 'object_name_example' # str | 
    uuid = 'uuid_example' # str | 
    var_from = 56 # int |  (optional)
    to = 56 # int |  (optional)
    before_revision = 56 # int |  (optional)
    limit = 10 # int |  (optional) (default to 10)

    try:
        # Read captured form submissions for a record
        api_response = api_instance.property_history_form_submissions(object_name, uuid, var_from=var_from, to=to, before_revision=before_revision, limit=limit)
        print("The response of RecordsApi->property_history_form_submissions:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling RecordsApi->property_history_form_submissions: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **object_name** | **str**|  | 
 **uuid** | **str**|  | 
 **var_from** | **int**|  | [optional] 
 **to** | **int**|  | [optional] 
 **before_revision** | **int**|  | [optional] 
 **limit** | **int**|  | [optional] [default to 10]

### Return type

[**ShowResponsePage**](ShowResponsePage.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: */*, application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**401** | Authentication is required or the token is invalid. |  -  |
**403** | The caller is missing a required role or scope. |  -  |
**404** | The requested resource was not found. |  -  |
**500** | An internal server error occurred. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **query**
> AdvancedRecordQueryResponse query(advanced_record_query_request)

Advanced graph-aware record query

Executes a two-pass GraphRAG query using natural language or a declarative plan. Returns records with scores and graph evidence.

### Example

* Bearer (Opaque) Authentication (bearerAuth):

```python
import caraer_client
from caraer_client.models.advanced_record_query_request import AdvancedRecordQueryRequest
from caraer_client.models.advanced_record_query_response import AdvancedRecordQueryResponse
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
    api_instance = caraer_client.RecordsApi(api_client)
    advanced_record_query_request = caraer_client.AdvancedRecordQueryRequest() # AdvancedRecordQueryRequest | 

    try:
        # Advanced graph-aware record query
        api_response = api_instance.query(advanced_record_query_request)
        print("The response of RecordsApi->query:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling RecordsApi->query: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **advanced_record_query_request** | [**AdvancedRecordQueryRequest**](AdvancedRecordQueryRequest.md)|  | 

### Return type

[**AdvancedRecordQueryResponse**](AdvancedRecordQueryResponse.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Query completed successfully |  -  |
**400** | Invalid query request |  -  |
**401** | Authentication is required or the token is invalid. |  -  |
**403** | The caller is missing a required role or scope. |  -  |
**404** | The requested resource was not found. |  -  |
**500** | An internal server error occurred. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **restore**
> SuccessResponseString restore(uuid)

Restore a deleted record

Restores a soft-deleted record identified by its UUID. Returns a SuccessResponse confirming that the record has been restored.

### Example

* Bearer (Opaque) Authentication (bearerAuth):

```python
import caraer_client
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
    api_instance = caraer_client.RecordsApi(api_client)
    uuid = 'uuid_example' # str | 

    try:
        # Restore a deleted record
        api_response = api_instance.restore(uuid)
        print("The response of RecordsApi->restore:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling RecordsApi->restore: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **uuid** | **str**|  | 

### Return type

[**SuccessResponseString**](SuccessResponseString.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Record restored successfully |  -  |
**404** | Record not found |  -  |
**500** | Internal server error |  -  |
**401** | Authentication is required or the token is invalid. |  -  |
**403** | The caller is missing a required role or scope. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **search**
> PaginationResponseObject search(search_request, archived=archived, parse=parse, record_return_format=record_return_format)

Search records

Performs a search for records based on the specified criteria in the request body. Returns a PaginationResponse containing matching records.

### Example

* Bearer (Opaque) Authentication (bearerAuth):

```python
import caraer_client
from caraer_client.models.pagination_response_object import PaginationResponseObject
from caraer_client.models.search_request import SearchRequest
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
    api_instance = caraer_client.RecordsApi(api_client)
    search_request = caraer_client.SearchRequest() # SearchRequest | Search criteria
    archived = False # bool | When set to 'true', includes soft-deleted records in the search results. (optional) (default to False)
    parse = 'parse_example' # str | Value presentation mode: omit/false/db for raw stored values; true/human_readable for display strings; structured for rich JSON (e.g. PropertyOption arrays, related records). (optional)
    record_return_format = 'LEGACY' # str | Format of the records to return. LEGACY, USER_FRIENDLY, EXPANDED, MINIMAL. (optional) (default to 'LEGACY')

    try:
        # Search records
        api_response = api_instance.search(search_request, archived=archived, parse=parse, record_return_format=record_return_format)
        print("The response of RecordsApi->search:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling RecordsApi->search: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **search_request** | [**SearchRequest**](SearchRequest.md)| Search criteria | 
 **archived** | **bool**| When set to &#39;true&#39;, includes soft-deleted records in the search results. | [optional] [default to False]
 **parse** | **str**| Value presentation mode: omit/false/db for raw stored values; true/human_readable for display strings; structured for rich JSON (e.g. PropertyOption arrays, related records). | [optional] 
 **record_return_format** | **str**| Format of the records to return. LEGACY, USER_FRIENDLY, EXPANDED, MINIMAL. | [optional] [default to &#39;LEGACY&#39;]

### Return type

[**PaginationResponseObject**](PaginationResponseObject.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Search completed successfully. data items are preview objects when preview is set, otherwise record payloads shaped by recordReturnFormat. |  -  |
**400** | Invalid search parameters |  -  |
**500** | Internal server error |  -  |
**401** | Authentication is required or the token is invalid. |  -  |
**403** | The caller is missing a required role or scope. |  -  |
**404** | The requested resource was not found. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **search_cross_object**
> PaginationResponsePreviewDTO search_cross_object(cross_object_record_search_request, archived=archived, parse=parse)

Search records across objects

Searches records across multiple object types in one request. Use fromObjectUuid + relationName to limit to relation target objects (e.g. event attendees), or objectUuids for an explicit list, or omit both to search all company objects (capped). Set indexedOnly to true for a bounded page of prefix suggestions from online indexes. Returns preview-shaped results suitable for relation pickers.

### Example

* Bearer (Opaque) Authentication (bearerAuth):

```python
import caraer_client
from caraer_client.models.cross_object_record_search_request import CrossObjectRecordSearchRequest
from caraer_client.models.pagination_response_preview_dto import PaginationResponsePreviewDTO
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
    api_instance = caraer_client.RecordsApi(api_client)
    cross_object_record_search_request = caraer_client.CrossObjectRecordSearchRequest() # CrossObjectRecordSearchRequest | 
    archived = False # bool | When true, includes archived records. (optional) (default to False)
    parse = 'parse_example' # str | Parse property values for display. (optional)

    try:
        # Search records across objects
        api_response = api_instance.search_cross_object(cross_object_record_search_request, archived=archived, parse=parse)
        print("The response of RecordsApi->search_cross_object:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling RecordsApi->search_cross_object: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **cross_object_record_search_request** | [**CrossObjectRecordSearchRequest**](CrossObjectRecordSearchRequest.md)|  | 
 **archived** | **bool**| When true, includes archived records. | [optional] [default to False]
 **parse** | **str**| Parse property values for display. | [optional] 

### Return type

[**PaginationResponsePreviewDTO**](PaginationResponsePreviewDTO.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Search completed successfully |  -  |
**400** | Invalid search parameters |  -  |
**401** | Authentication is required or the token is invalid. |  -  |
**403** | The caller is missing a required role or scope. |  -  |
**404** | The requested resource was not found. |  -  |
**500** | An internal server error occurred. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **show**
> ShowResponseObject show(uuid, object=object, record_return_format=record_return_format, parse=parse, fields=fields)

Get record details

Retrieves detailed information about a record by its UUID. Returns a ShowResponse containing the record details. Prefer GET /{objectName}/{uuid} when the object context is known.

### Example

* Bearer (Opaque) Authentication (bearerAuth):

```python
import caraer_client
from caraer_client.models.show_response_object import ShowResponseObject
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
    api_instance = caraer_client.RecordsApi(api_client)
    uuid = 'uuid_example' # str | 
    object = 'object_example' # str | Optional object name to resolve the record in a specific object context. (optional)
    record_return_format = 'LEGACY' # str | Format of the record to return. LEGACY, USER_FRIENDLY, EXPANDED, MINIMAL. (optional) (default to 'LEGACY')
    parse = 'parse_example' # str | Value presentation mode: omit/false/db for raw stored values; true/human_readable for display strings; structured for rich JSON (e.g. PropertyOption arrays, related records). (optional)
    fields = 'fields_example' # str | Comma-separated property names to include (for example: name,status). When omitted, all properties are returned. (optional)

    try:
        # Get record details
        api_response = api_instance.show(uuid, object=object, record_return_format=record_return_format, parse=parse, fields=fields)
        print("The response of RecordsApi->show:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling RecordsApi->show: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **uuid** | **str**|  | 
 **object** | **str**| Optional object name to resolve the record in a specific object context. | [optional] 
 **record_return_format** | **str**| Format of the record to return. LEGACY, USER_FRIENDLY, EXPANDED, MINIMAL. | [optional] [default to &#39;LEGACY&#39;]
 **parse** | **str**| Value presentation mode: omit/false/db for raw stored values; true/human_readable for display strings; structured for rich JSON (e.g. PropertyOption arrays, related records). | [optional] 
 **fields** | **str**| Comma-separated property names to include (for example: name,status). When omitted, all properties are returned. | [optional] 

### Return type

[**ShowResponseObject**](ShowResponseObject.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Record retrieved successfully |  -  |
**404** | Record not found |  -  |
**401** | Authentication is required or the token is invalid. |  -  |
**403** | The caller is missing a required role or scope. |  -  |
**500** | An internal server error occurred. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **show_by_object**
> ShowResponseObject show_by_object(object_name, uuid, record_return_format=record_return_format, parse=parse)

Get record details by object

Retrieves a record by object name and UUID. Same response as GET /{uuid}?object={objectName}.

### Example

* Bearer (Opaque) Authentication (bearerAuth):

```python
import caraer_client
from caraer_client.models.show_response_object import ShowResponseObject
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
    api_instance = caraer_client.RecordsApi(api_client)
    object_name = 'object_name_example' # str | 
    uuid = 'uuid_example' # str | 
    record_return_format = 'LEGACY' # str | Format of the record to return. LEGACY, USER_FRIENDLY, EXPANDED, MINIMAL. (optional) (default to 'LEGACY')
    parse = 'parse_example' # str | Value presentation mode: omit/false/db for raw stored values; true/human_readable for display strings; structured for rich JSON (e.g. PropertyOption arrays, related records). (optional)

    try:
        # Get record details by object
        api_response = api_instance.show_by_object(object_name, uuid, record_return_format=record_return_format, parse=parse)
        print("The response of RecordsApi->show_by_object:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling RecordsApi->show_by_object: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **object_name** | **str**|  | 
 **uuid** | **str**|  | 
 **record_return_format** | **str**| Format of the record to return. LEGACY, USER_FRIENDLY, EXPANDED, MINIMAL. | [optional] [default to &#39;LEGACY&#39;]
 **parse** | **str**| Value presentation mode: omit/false/db for raw stored values; true/human_readable for display strings; structured for rich JSON (e.g. PropertyOption arrays, related records). | [optional] 

### Return type

[**ShowResponseObject**](ShowResponseObject.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Record retrieved successfully |  -  |
**404** | Record not found |  -  |
**401** | Authentication is required or the token is invalid. |  -  |
**403** | The caller is missing a required role or scope. |  -  |
**500** | An internal server error occurred. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **suggest_analytics_widgets**
> SuccessResponseSuggestAnalyticsWidgetsResponse suggest_analytics_widgets(suggest_analytics_widgets_request)

Suggest analytics widgets with AI

Uses structured OpenAI output plus schema validation to propose dashboard charts for an object. Returns an empty list when AI is unavailable.

### Example

* Bearer (Opaque) Authentication (bearerAuth):

```python
import caraer_client
from caraer_client.models.success_response_suggest_analytics_widgets_response import SuccessResponseSuggestAnalyticsWidgetsResponse
from caraer_client.models.suggest_analytics_widgets_request import SuggestAnalyticsWidgetsRequest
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
    api_instance = caraer_client.RecordsApi(api_client)
    suggest_analytics_widgets_request = caraer_client.SuggestAnalyticsWidgetsRequest() # SuggestAnalyticsWidgetsRequest | 

    try:
        # Suggest analytics widgets with AI
        api_response = api_instance.suggest_analytics_widgets(suggest_analytics_widgets_request)
        print("The response of RecordsApi->suggest_analytics_widgets:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling RecordsApi->suggest_analytics_widgets: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **suggest_analytics_widgets_request** | [**SuggestAnalyticsWidgetsRequest**](SuggestAnalyticsWidgetsRequest.md)|  | 

### Return type

[**SuccessResponseSuggestAnalyticsWidgetsResponse**](SuccessResponseSuggestAnalyticsWidgetsResponse.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Suggestions generated (may be empty) |  -  |
**400** | Invalid request |  -  |
**404** | Object not found |  -  |
**401** | Authentication is required or the token is invalid. |  -  |
**403** | The caller is missing a required role or scope. |  -  |
**500** | An internal server error occurred. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **update**
> UpdateResponse update(uuid, object_name, record_dto, parse=parse, ignore_errors=ignore_errors, record_return_format=record_return_format)

Update a record

Updates a record's details identified by its UUID. The record data is provided as a RecordDTO. Returns an UpdateResponse with the updated record. Validation: Record properties are validated according to the property rules defined for the object. Each property may have validation rules such as required, type constraints, character limits, uniqueness, etc.

### Example

* Bearer (Opaque) Authentication (bearerAuth):

```python
import caraer_client
from caraer_client.models.record_dto import RecordDTO
from caraer_client.models.update_response import UpdateResponse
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
    api_instance = caraer_client.RecordsApi(api_client)
    uuid = 'uuid_example' # str | 
    object_name = 'object_name_example' # str | 
    record_dto = caraer_client.RecordDTO() # RecordDTO | Direct record body or {objectName, record} envelope to update
    parse = 'parse_example' # str | Value presentation mode: omit/false/db for raw stored values; true/human_readable for display strings; structured for rich JSON (e.g. PropertyOption arrays, related records). (optional)
    ignore_errors = False # bool | If 'true', allows the update to proceed while ignoring certain non-critical validation errors, when supported. (optional) (default to False)
    record_return_format = 'LEGACY' # str | Format of the record to return. LEGACY, USER_FRIENDLY, EXPANDED, MINIMAL. (optional) (default to 'LEGACY')

    try:
        # Update a record
        api_response = api_instance.update(uuid, object_name, record_dto, parse=parse, ignore_errors=ignore_errors, record_return_format=record_return_format)
        print("The response of RecordsApi->update:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling RecordsApi->update: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **uuid** | **str**|  | 
 **object_name** | **str**|  | 
 **record_dto** | [**RecordDTO**](RecordDTO.md)| Direct record body or {objectName, record} envelope to update | 
 **parse** | **str**| Value presentation mode: omit/false/db for raw stored values; true/human_readable for display strings; structured for rich JSON (e.g. PropertyOption arrays, related records). | [optional] 
 **ignore_errors** | **bool**| If &#39;true&#39;, allows the update to proceed while ignoring certain non-critical validation errors, when supported. | [optional] [default to False]
 **record_return_format** | **str**| Format of the record to return. LEGACY, USER_FRIENDLY, EXPANDED, MINIMAL. | [optional] [default to &#39;LEGACY&#39;]

### Return type

[**UpdateResponse**](UpdateResponse.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Record updated successfully |  -  |
**400** | Invalid input data |  -  |
**404** | Record not found |  -  |
**500** | Internal server error |  -  |
**401** | Authentication is required or the token is invalid. |  -  |
**403** | The caller is missing a required role or scope. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **update_by_uuid**
> UpdateResponse update_by_uuid(uuid, record_dto, object=object, parse=parse, ignore_errors=ignore_errors, record_return_format=record_return_format)

Update a record by UUID

Updates a record identified by UUID. Optional object query param resolves the object context (same as GET /{uuid}?object=...). When omitted, the record's current/primary object is used. Prefer PUT /{objectName}/{uuid} when the object context is known.

### Example

* Bearer (Opaque) Authentication (bearerAuth):

```python
import caraer_client
from caraer_client.models.record_dto import RecordDTO
from caraer_client.models.update_response import UpdateResponse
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
    api_instance = caraer_client.RecordsApi(api_client)
    uuid = 'uuid_example' # str | 
    record_dto = caraer_client.RecordDTO() # RecordDTO | 
    object = 'object_example' # str | Optional object name to resolve the record in a specific object context. (optional)
    parse = 'parse_example' # str | Value presentation mode: omit/false/db for raw stored values; true/human_readable for display strings; structured for rich JSON (e.g. PropertyOption arrays, related records). (optional)
    ignore_errors = False # bool | If 'true', allows the update to proceed while ignoring certain non-critical validation errors, when supported. (optional) (default to False)
    record_return_format = 'LEGACY' # str | Format of the record to return. LEGACY, USER_FRIENDLY, EXPANDED, MINIMAL. (optional) (default to 'LEGACY')

    try:
        # Update a record by UUID
        api_response = api_instance.update_by_uuid(uuid, record_dto, object=object, parse=parse, ignore_errors=ignore_errors, record_return_format=record_return_format)
        print("The response of RecordsApi->update_by_uuid:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling RecordsApi->update_by_uuid: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **uuid** | **str**|  | 
 **record_dto** | [**RecordDTO**](RecordDTO.md)|  | 
 **object** | **str**| Optional object name to resolve the record in a specific object context. | [optional] 
 **parse** | **str**| Value presentation mode: omit/false/db for raw stored values; true/human_readable for display strings; structured for rich JSON (e.g. PropertyOption arrays, related records). | [optional] 
 **ignore_errors** | **bool**| If &#39;true&#39;, allows the update to proceed while ignoring certain non-critical validation errors, when supported. | [optional] [default to False]
 **record_return_format** | **str**| Format of the record to return. LEGACY, USER_FRIENDLY, EXPANDED, MINIMAL. | [optional] [default to &#39;LEGACY&#39;]

### Return type

[**UpdateResponse**](UpdateResponse.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Record updated successfully |  -  |
**400** | Invalid input data |  -  |
**404** | Record not found |  -  |
**500** | Internal server error |  -  |
**401** | Authentication is required or the token is invalid. |  -  |
**403** | The caller is missing a required role or scope. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **update_relation_edge**
> SuccessResponseString update_relation_edge(from_uuid, relation_name, to_uuid, relation_edge_request_dto)

Update relation edge properties

Patches values stored on an existing relation edge. Only keys present in edgeProperties are written. A null value clears a key. Send primary alone to change the primary flag on an existing link.

### Example

* Bearer (Opaque) Authentication (bearerAuth):

```python
import caraer_client
from caraer_client.models.relation_edge_request_dto import RelationEdgeRequestDTO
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
    api_instance = caraer_client.RecordsApi(api_client)
    from_uuid = 'from_uuid_example' # str | 
    relation_name = 'relation_name_example' # str | 
    to_uuid = 'to_uuid_example' # str | 
    relation_edge_request_dto = caraer_client.RelationEdgeRequestDTO() # RelationEdgeRequestDTO | 

    try:
        # Update relation edge properties
        api_response = api_instance.update_relation_edge(from_uuid, relation_name, to_uuid, relation_edge_request_dto)
        print("The response of RecordsApi->update_relation_edge:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling RecordsApi->update_relation_edge: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **from_uuid** | **str**|  | 
 **relation_name** | **str**|  | 
 **to_uuid** | **str**|  | 
 **relation_edge_request_dto** | [**RelationEdgeRequestDTO**](RelationEdgeRequestDTO.md)|  | 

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
**200** | Relation updated successfully |  -  |
**400** | Unknown or invalid edge property |  -  |
**404** | One or more entities not found |  -  |
**401** | Authentication is required or the token is invalid. |  -  |
**403** | The caller is missing a required role or scope. |  -  |
**500** | An internal server error occurred. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

