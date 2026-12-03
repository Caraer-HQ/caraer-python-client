# Filter

DTO representing a filter composed of filter groups for querying records. The filter groups are combined using a logical OR operation. The filter items within each group are combined using a logical AND operation.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**strict** | **bool** | Reject stale or unreadable filter properties instead of dropping conditions. Recommended for exports and automation. | [optional] 
**groups** | [**List[FilterGroup]**](FilterGroup.md) | A collection of filter groups. | [optional] 
**event_participant_uuids** | **List[str]** | Optional participant UUIDs for event records, intersected with the ordinary filter before paging. Omit for all; an empty list matches none. Uses organiser plus the effective Event trait attendee relations. | [optional] 

## Example

```python
from caraer_client.models.filter import Filter

# TODO update the JSON string below
json = "{}"
# create an instance of Filter from a JSON string
filter_instance = Filter.from_json(json)
# print the JSON string representation of the object
print(Filter.to_json())

# convert the object into a dict
filter_dict = filter_instance.to_dict()
# create an instance of Filter from a dict
filter_from_dict = Filter.from_dict(filter_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


