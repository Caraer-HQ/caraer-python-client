# PaginationResponseWebpageAccessGrantDTO

Response object for paginated data.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**message** | **str** | A message detailing the result of the operation. | [optional] 
**data** | [**List[WebpageAccessGrantDTO]**](WebpageAccessGrantDTO.md) | The data returned in the current page of the pagination. | [optional] 
**total** | **int** | The total number of items available. | [optional] 
**page** | **int** | The current page number (starts from 1). | [optional] 
**per_page** | **int** | The number of items displayed per page. | [optional] 
**last_page** | **int** | The last page number available for the pagination. | [optional] 
**strict_filter_applied** | **bool** | True only when the record index validated every supplied filter predicate. Clients requiring strict selection must check this acknowledgement. | [optional] 
**selection_restricted** | **bool** | Whether caller record-access filters may exclude otherwise matching records; present on strict record-index queries. It never includes the filter rules. | [optional] 

## Example

```python
from caraer_client.models.pagination_response_webpage_access_grant_dto import PaginationResponseWebpageAccessGrantDTO

# TODO update the JSON string below
json = "{}"
# create an instance of PaginationResponseWebpageAccessGrantDTO from a JSON string
pagination_response_webpage_access_grant_dto_instance = PaginationResponseWebpageAccessGrantDTO.from_json(json)
# print the JSON string representation of the object
print(PaginationResponseWebpageAccessGrantDTO.to_json())

# convert the object into a dict
pagination_response_webpage_access_grant_dto_dict = pagination_response_webpage_access_grant_dto_instance.to_dict()
# create an instance of PaginationResponseWebpageAccessGrantDTO from a dict
pagination_response_webpage_access_grant_dto_from_dict = PaginationResponseWebpageAccessGrantDTO.from_dict(pagination_response_webpage_access_grant_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


