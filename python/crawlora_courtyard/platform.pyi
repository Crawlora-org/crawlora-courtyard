from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'msg': NotRequired[Any],
}, total=False)

ModelCourtyardUserResponse = TypedDict('ModelCourtyardUserResponse', {
    'holdings': NotRequired[dict[str, Any]],
    'lookup': NotRequired[str],
    'profile': NotRequired[dict[str, Any]],
    'user_id': NotRequired[str],
    'username': NotRequired[str],
    'wallet_record': NotRequired[dict[str, Any]],
}, total=False)

ModelCourtyardSourceObject = dict[str, Any]

ModelCourtyardPriceSetDirectory = TypedDict('ModelCourtyardPriceSetDirectory', {
    'category': NotRequired[str],
    'currency': NotRequired[str],
    'heading': NotRequired[str],
    'page': NotRequired[int],
    'pagination': NotRequired[list[ModelCourtyardPriceSearchChoice]],
    'sets': NotRequired[list[ModelCourtyardPriceSetLink]],
    'summary': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelCourtyardPriceSetLink = TypedDict('ModelCourtyardPriceSetLink', {
    'card_count_label': NotRequired[str],
    'href': NotRequired[str],
    'text': NotRequired[str],
    'value': NotRequired[str],
}, total=False)

ModelCourtyardPriceSearchChoice = TypedDict('ModelCourtyardPriceSearchChoice', {
    'href': NotRequired[str],
    'selected': NotRequired[bool],
    'text': NotRequired[str],
    'value': NotRequired[str],
}, total=False)

ModelCourtyardPriceSetPage = TypedDict('ModelCourtyardPriceSetPage', {
    'category': NotRequired[str],
    'category_label': NotRequired[str],
    'columns': NotRequired[list[str]],
    'currency': NotRequired[str],
    'empty_text': NotRequired[str],
    'graders': NotRequired[list[ModelCourtyardPriceSearchChoice]],
    'heading': NotRequired[str],
    'next': NotRequired[ModelCourtyardPriceSearchLink],
    'page': NotRequired[int],
    'q': NotRequired[str],
    'rows': NotRequired[list[list[ModelCourtyardPriceSearchCell]]],
    'set': NotRequired[str],
    'set_directory': NotRequired[ModelCourtyardPriceSearchLink],
    'sorts': NotRequired[list[ModelCourtyardPriceSearchChoice]],
    'summary': NotRequired[str],
    'total': NotRequired[int],
    'total_value': NotRequired[str],
}, total=False)

ModelCourtyardPriceSearchLink = TypedDict('ModelCourtyardPriceSearchLink', {
    'href': NotRequired[str],
    'text': NotRequired[str],
}, total=False)

ModelCourtyardPriceSearchCell = TypedDict('ModelCourtyardPriceSearchCell', {
    'images': NotRequired[list[ModelCourtyardPriceSearchImage]],
    'links': NotRequired[list[ModelCourtyardPriceSearchLink]],
    'text': NotRequired[str],
}, total=False)

ModelCourtyardPriceSearchImage = TypedDict('ModelCourtyardPriceSearchImage', {
    'alt': NotRequired[str],
    'src': NotRequired[str],
    'srcset': NotRequired[str],
}, total=False)

ModelCourtyardPriceSearchPage = TypedDict('ModelCourtyardPriceSearchPage', {
    'category': NotRequired[str],
    'columns': NotRequired[list[str]],
    'currency': NotRequired[str],
    'empty_text': NotRequired[str],
    'graders': NotRequired[list[ModelCourtyardPriceSearchChoice]],
    'heading': NotRequired[str],
    'next': NotRequired[ModelCourtyardPriceSearchLink],
    'page': NotRequired[int],
    'q': NotRequired[str],
    'rows': NotRequired[list[list[ModelCourtyardPriceSearchCell]]],
    'sorts': NotRequired[list[ModelCourtyardPriceSearchChoice]],
    'summary': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelCourtyardPriceCategories = TypedDict('ModelCourtyardPriceCategories', {
    'groups': NotRequired[list[ModelCourtyardPriceCategoryGroup]],
    'heading': NotRequired[str],
}, total=False)

ModelCourtyardPriceCategoryGroup = TypedDict('ModelCourtyardPriceCategoryGroup', {
    'categories': NotRequired[list[ModelCourtyardPriceCategory]],
    'href': NotRequired[str],
    'label': NotRequired[str],
}, total=False)

ModelCourtyardPriceCategory = TypedDict('ModelCourtyardPriceCategory', {
    'count_label': NotRequired[str],
    'display_count': NotRequired[str],
    'href': NotRequired[str],
    'text': NotRequired[str],
    'value': NotRequired[str],
}, total=False)

ModelCourtyardPriceCardPage = TypedDict('ModelCourtyardPriceCardPage', {
    'artwork': NotRequired[list[ModelCourtyardPriceSearchImage]],
    'card': NotRequired[str],
    'category': NotRequired[str],
    'facts': NotRequired[list[ModelCourtyardPriceCardFact]],
    'grade': NotRequired[str],
    'grade_comparison': NotRequired[str],
    'grade_table': NotRequired[ModelCourtyardPriceCardGradeTable],
    'grader_groups': NotRequired[list[ModelCourtyardPriceCardGraderGroup]],
    'grades': NotRequired[list[ModelCourtyardPriceCardGrade]],
    'heading': NotRequired[str],
    'methodology': NotRequired[ModelCourtyardPriceCardMethodology],
    'price': NotRequired[str],
    'price_change': NotRequired[str],
    'related_cards': NotRequired[list[ModelCourtyardPriceSearchCell]],
    'sales': NotRequired[ModelCourtyardPriceCardSales],
    'set': NotRequired[str],
    'sources': NotRequired[ModelCourtyardPriceSearchCell],
    'statistics': NotRequired[list[ModelCourtyardPriceCardFact]],
    'subtitle': NotRequired[str],
    'valuation_label': NotRequired[str],
}, total=False)

ModelCourtyardPriceCardFact = TypedDict('ModelCourtyardPriceCardFact', {
    'label': NotRequired[str],
    'value': NotRequired[str],
}, total=False)

ModelCourtyardPriceCardSales = TypedDict('ModelCourtyardPriceCardSales', {
    'columns': NotRequired[list[str]],
    'heading': NotRequired[str],
    'more_text': NotRequired[str],
    'rows': NotRequired[list[list[ModelCourtyardPriceSearchCell]]],
    'summary': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelCourtyardPriceCardMethodology = TypedDict('ModelCourtyardPriceCardMethodology', {
    'grade_summaries': NotRequired[list[ModelCourtyardPriceSearchCell]],
    'grade_summary_heading': NotRequired[str],
    'heading': NotRequired[str],
    'paragraphs': NotRequired[list[ModelCourtyardPriceSearchCell]],
}, total=False)

ModelCourtyardPriceCardGrade = TypedDict('ModelCourtyardPriceCardGrade', {
    'accessible_label': NotRequired[str],
    'href': NotRequired[str],
    'selected': NotRequired[bool],
    'text': NotRequired[str],
    'value': NotRequired[str],
}, total=False)

ModelCourtyardPriceCardGraderGroup = TypedDict('ModelCourtyardPriceCardGraderGroup', {
    'grade_values': NotRequired[list[str]],
    'label': NotRequired[str],
    'selected': NotRequired[bool],
}, total=False)

ModelCourtyardPriceCardGradeTable = TypedDict('ModelCourtyardPriceCardGradeTable', {
    'columns': NotRequired[list[str]],
    'heading': NotRequired[str],
    'rows': NotRequired[list[ModelCourtyardPriceCardGradeRow]],
}, total=False)

ModelCourtyardPriceCardGradeRow = TypedDict('ModelCourtyardPriceCardGradeRow', {
    'cells': NotRequired[list[ModelCourtyardPriceCardGradeCell]],
    'grade': NotRequired[str],
    'link': NotRequired[ModelCourtyardPriceSearchLink],
    'selected': NotRequired[bool],
}, total=False)

ModelCourtyardPriceCardGradeCell = TypedDict('ModelCourtyardPriceCardGradeCell', {
    'images': NotRequired[list[ModelCourtyardPriceSearchImage]],
    'links': NotRequired[list[ModelCourtyardPriceSearchLink]],
    'text': NotRequired[str],
    'title': NotRequired[str],
}, total=False)

ModelCourtyardPriceGuidePage = TypedDict('ModelCourtyardPriceGuidePage', {
    'category_directory': NotRequired[ModelCourtyardPriceCategories],
    'featured_groups': NotRequired[list[ModelCourtyardPriceGuideFeaturedGroup]],
    'heading': NotRequired[str],
    'intro': NotRequired[str],
    'methodology': NotRequired[list[ModelCourtyardPriceSearchCell]],
    'methodology_heading': NotRequired[str],
    'most_traded': NotRequired[list[ModelCourtyardPriceGuideRank]],
    'most_traded_heading': NotRequired[str],
    'popular_sets': NotRequired[list[ModelCourtyardPriceGuidePopularSet]],
    'popular_sets_heading': NotRequired[str],
    'recent_sales': NotRequired[list[ModelCourtyardPriceGuideSale]],
    'recent_sales_heading': NotRequired[str],
    'search_max_length': NotRequired[int],
    'search_placeholder': NotRequired[str],
    'suggested_searches': NotRequired[list[ModelCourtyardPriceSearchChoice]],
}, total=False)

ModelCourtyardPriceGuideSale = TypedDict('ModelCourtyardPriceGuideSale', {
    'date': NotRequired[str],
    'date_label': NotRequired[str],
    'grade': NotRequired[str],
    'href': NotRequired[str],
    'images': NotRequired[list[ModelCourtyardPriceSearchImage]],
    'price': NotRequired[str],
    'source': NotRequired[str],
    'text': NotRequired[str],
    'title': NotRequired[str],
}, total=False)

ModelCourtyardPriceGuidePopularSet = TypedDict('ModelCourtyardPriceGuidePopularSet', {
    'href': NotRequired[str],
    'metadata': NotRequired[str],
    'text': NotRequired[str],
}, total=False)

ModelCourtyardPriceGuideRank = TypedDict('ModelCourtyardPriceGuideRank', {
    'change': NotRequired[str],
    'change_label': NotRequired[str],
    'grade': NotRequired[str],
    'href': NotRequired[str],
    'images': NotRequired[list[ModelCourtyardPriceSearchImage]],
    'price': NotRequired[str],
    'rank': NotRequired[int],
    'sales_label': NotRequired[str],
    'stage_image': NotRequired[str],
    'text': NotRequired[str],
}, total=False)

ModelCourtyardPriceGuideFeaturedGroup = TypedDict('ModelCourtyardPriceGuideFeaturedGroup', {
    'cards': NotRequired[list[ModelCourtyardPriceGuideFeaturedCard]],
    'label': NotRequired[str],
}, total=False)

ModelCourtyardPriceGuideFeaturedCard = TypedDict('ModelCourtyardPriceGuideFeaturedCard', {
    'images': NotRequired[list[ModelCourtyardPriceSearchImage]],
    'label': NotRequired[str],
    'links': NotRequired[list[ModelCourtyardPriceSearchLink]],
    'text': NotRequired[str],
}, total=False)

ModelCourtyardPackEntry = TypedDict('ModelCourtyardPackEntry', {
    'last_modified': NotRequired[str],
    'slug': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelCourtyardMarketPage = TypedDict('ModelCourtyardMarketPage', {
    'facets': NotRequired[dict[str, dict[str, int]]],
    'facets_stats': NotRequired[dict[str, Any]],
    'hits': NotRequired[list[dict[str, Any]]],
    'hits_per_page': NotRequired[int],
    'index': NotRequired[str],
    'nb_hits': NotRequired[int],
    'nb_pages': NotRequired[int],
    'page': NotRequired[int],
    'search_controls': NotRequired[ModelCourtyardMarketSearchControls],
}, total=False)

ModelCourtyardMarketSearchControls = TypedDict('ModelCourtyardMarketSearchControls', {
    'category_groups': NotRequired[list[ModelCourtyardMarketCategoryGroup]],
    'collection_facet': NotRequired[str],
    'default_listing_filter': NotRequired[str],
    'default_page_size': NotRequired[int],
    'default_sort': NotRequired[str],
    'facet_controls': NotRequired[list[ModelCourtyardMarketFacetControl]],
    'facet_names': NotRequired[list[str]],
    'max_values_per_facet': NotRequired[int],
    'page_sizes': NotRequired[list[int]],
    'range_controls': NotRequired[list[ModelCourtyardMarketRangeControl]],
    'sealed_collections': NotRequired[list[str]],
    'sorts': NotRequired[list[ModelCourtyardMarketSortOption]],
}, total=False)

ModelCourtyardMarketSortOption = TypedDict('ModelCourtyardMarketSortOption', {
    'direction': NotRequired[str],
    'label': NotRequired[str],
    'value': NotRequired[str],
}, total=False)

ModelCourtyardMarketRangeControl = TypedDict('ModelCourtyardMarketRangeControl', {
    'field': NotRequired[str],
    'label': NotRequired[str],
    'lower_bound': NotRequired[str],
    'preset_labels': NotRequired[list[str]],
    'upper_bound': NotRequired[str],
}, total=False)

ModelCourtyardMarketFacetControl = TypedDict('ModelCourtyardMarketFacetControl', {
    'field': NotRequired[str],
    'label': NotRequired[str],
}, total=False)

ModelCourtyardMarketCategoryGroup = TypedDict('ModelCourtyardMarketCategoryGroup', {
    'attribute': NotRequired[str],
    'id': NotRequired[str],
    'label': NotRequired[str],
    'subcategories': NotRequired[list[str]],
}, total=False)

ModelCourtyardMarketSearchOptions = TypedDict('ModelCourtyardMarketSearchOptions', {
    'facets': NotRequired[dict[str, list[str]]],
    'max_fmv_usd': NotRequired[float],
    'max_price_usd': NotRequired[float],
    'min_fmv_usd': NotRequired[float],
    'min_price_usd': NotRequired[float],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'q': NotRequired[str],
    'sort': NotRequired[str],
}, total=False)

ModelCourtyardMarketFacetValues = TypedDict('ModelCourtyardMarketFacetValues', {
    'exhaustive_facet_count': NotRequired[bool],
    'facet': NotRequired[str],
    'index': NotRequired[str],
    'limit': NotRequired[int],
    'query': NotRequired[str],
    'scoped_facet_keys': NotRequired[list[str]],
    'values': NotRequired[list[ModelCourtyardMarketFacetValue]],
}, total=False)

ModelCourtyardMarketFacetValue = TypedDict('ModelCourtyardMarketFacetValue', {
    'count': NotRequired[int],
    'highlighted': NotRequired[str],
    'value': NotRequired[str],
}, total=False)

ModelCourtyardMarketFacetValueOptions = TypedDict('ModelCourtyardMarketFacetValueOptions', {
    'facet': NotRequired[str],
    'facets': NotRequired[dict[str, list[str]]],
    'limit': NotRequired[int],
    'max_fmv_usd': NotRequired[float],
    'max_price_usd': NotRequired[float],
    'min_fmv_usd': NotRequired[float],
    'min_price_usd': NotRequired[float],
    'q': NotRequired[str],
}, total=False)

CourtyardAssetResponse = Any
CourtyardAssetParams = TypedDict('CourtyardAssetParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'proof_of_integrity': Required[str],
    'view': NotRequired[Literal['product', 'native']],
}, total=False)

CourtyardAssetEstimateResponse = Any
CourtyardAssetEstimateParams = TypedDict('CourtyardAssetEstimateParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'proof_of_integrity': Required[str],
}, total=False)

CourtyardAssetTransactionsResponse = Any
CourtyardAssetTransactionsParams = TypedDict('CourtyardAssetTransactionsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'proof_of_integrity': Required[str],
}, total=False)

CourtyardOwnershipResponse = Any
CourtyardOwnershipParams = TypedDict('CourtyardOwnershipParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'owner': Required[str],
    'wallet_type': NotRequired[Literal['internal', 'external', 'both']],
    'offset': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

CourtyardCollectionAttributesResponse = Any
CourtyardCollectionAttributesParams = TypedDict('CourtyardCollectionAttributesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'collection': Required[str],
}, total=False)

CourtyardEventsResponse = Any
CourtyardEventsParams = TypedDict('CourtyardEventsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

CourtyardEventResponse = Any
CourtyardEventParams = TypedDict('CourtyardEventParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
}, total=False)

CourtyardLeaderboardResponse = Any
CourtyardLeaderboardParams = TypedDict('CourtyardLeaderboardParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'year': NotRequired[int],
    'month': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

CourtyardMarketResponse = Any
CourtyardMarketParams = TypedDict('CourtyardMarketParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

CourtyardActivityResponse = Any
CourtyardActivityParams = TypedDict('CourtyardActivityParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'offset': NotRequired[int],
    'limit': NotRequired[int],
    'tx_type': NotRequired[Literal['sale', 'mint', 'transfer']],
    'user': NotRequired[str],
    'exclude_user': NotRequired[str],
}, total=False)

CourtyardMarketFacetValuesBody = ModelCourtyardMarketFacetValueOptions
CourtyardMarketFacetValuesResponse = Any
CourtyardMarketFacetValuesParams = TypedDict('CourtyardMarketFacetValuesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'body': Required[CourtyardMarketFacetValuesBody],
}, total=False)

CourtyardRecentlyListedResponse = Any
CourtyardRecentlyListedParams = TypedDict('CourtyardRecentlyListedParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'limit': NotRequired[int],
}, total=False)

CourtyardMarketSearchBody = ModelCourtyardMarketSearchOptions
CourtyardMarketSearchResponse = Any
CourtyardMarketSearchParams = TypedDict('CourtyardMarketSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'body': Required[CourtyardMarketSearchBody],
}, total=False)

CourtyardTransactionResponse = Any
CourtyardTransactionParams = TypedDict('CourtyardTransactionParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'tx_hash': Required[str],
}, total=False)

CourtyardPacksResponse = Any
CourtyardPacksParams = TypedDict('CourtyardPacksParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

CourtyardPackCatalogResponse = Any
CourtyardPackCatalogParams = TypedDict('CourtyardPackCatalogParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'sort': NotRequired[Literal['pulls24h']],
    'view': NotRequired[Literal['card']],
}, total=False)

CourtyardPackResponse = Any
CourtyardPackParams = TypedDict('CourtyardPackParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
    'view': NotRequired[Literal['product', 'native']],
}, total=False)

CourtyardPackPullsResponse = Any
CourtyardPackPullsParams = TypedDict('CourtyardPackPullsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
    'limit': NotRequired[int],
}, total=False)

CourtyardPackStockResponse = Any
CourtyardPackStockParams = TypedDict('CourtyardPackStockParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
}, total=False)

CourtyardPriceGuideResponse = Any
CourtyardPriceGuideParams = TypedDict('CourtyardPriceGuideParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

CourtyardPriceCardResponse = Any
CourtyardPriceCardParams = TypedDict('CourtyardPriceCardParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'category': Required[str],
    'set': Required[str],
    'card': Required[str],
    'grade': NotRequired[str],
}, total=False)

CourtyardPriceCategoriesResponse = Any
CourtyardPriceCategoriesParams = TypedDict('CourtyardPriceCategoriesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

CourtyardPriceCategoryResponse = Any
CourtyardPriceCategoryParams = TypedDict('CourtyardPriceCategoryParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'category': Required[str],
    'grader': NotRequired[str],
    'sort': NotRequired[Literal['price_desc', 'price_asc']],
    'page': NotRequired[int],
}, total=False)

CourtyardPriceSearchResponse = Any
CourtyardPriceSearchParams = TypedDict('CourtyardPriceSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': Required[str],
    'refine': NotRequired[str],
    'category': NotRequired[str],
    'grader': NotRequired[str],
    'sort': NotRequired[Literal['relevance', 'sales_desc', 'price_desc', 'price_asc']],
    'page': NotRequired[int],
}, total=False)

CourtyardPriceSetResponse = Any
CourtyardPriceSetParams = TypedDict('CourtyardPriceSetParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'category': Required[str],
    'set': Required[str],
    'grader': NotRequired[str],
    'sort': NotRequired[Literal['value', 'traded']],
    'page': NotRequired[int],
}, total=False)

CourtyardPriceSetsResponse = Any
CourtyardPriceSetsParams = TypedDict('CourtyardPriceSetsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'category': Required[str],
    'page': NotRequired[int],
}, total=False)

CourtyardRecentPullsResponse = Any
CourtyardRecentPullsParams = TypedDict('CourtyardRecentPullsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'limit': NotRequired[int],
    'image_metadata': NotRequired[Literal['lqip']],
    'vending_machine_ids': NotRequired[list[str]],
}, total=False)

CourtyardUserResponse = Any
CourtyardUserParams = TypedDict('CourtyardUserParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'user': Required[str],
    'wallet_type': NotRequired[Literal['internal', 'external', 'both']],
    'offset': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

class CourtyardGroup:
    @overload
    def asset(self, **params: Unpack[CourtyardAssetStreamParams]) -> BinaryIO: ...
    @overload
    def asset(self, **params: Unpack[CourtyardAssetTextResponseParams]) -> str: ...
    @overload
    def asset(self, **params: Unpack[CourtyardAssetDefaultParams]) -> CourtyardAssetResponse: ...
    @overload
    def asset_estimate(self, **params: Unpack[CourtyardAssetEstimateStreamParams]) -> BinaryIO: ...
    @overload
    def asset_estimate(self, **params: Unpack[CourtyardAssetEstimateTextResponseParams]) -> str: ...
    @overload
    def asset_estimate(self, **params: Unpack[CourtyardAssetEstimateDefaultParams]) -> CourtyardAssetEstimateResponse: ...
    @overload
    def asset_transactions(self, **params: Unpack[CourtyardAssetTransactionsStreamParams]) -> BinaryIO: ...
    @overload
    def asset_transactions(self, **params: Unpack[CourtyardAssetTransactionsTextResponseParams]) -> str: ...
    @overload
    def asset_transactions(self, **params: Unpack[CourtyardAssetTransactionsDefaultParams]) -> CourtyardAssetTransactionsResponse: ...
    @overload
    def ownership(self, **params: Unpack[CourtyardOwnershipStreamParams]) -> BinaryIO: ...
    @overload
    def ownership(self, **params: Unpack[CourtyardOwnershipTextResponseParams]) -> str: ...
    @overload
    def ownership(self, **params: Unpack[CourtyardOwnershipDefaultParams]) -> CourtyardOwnershipResponse: ...
    @overload
    def collection_attributes(self, **params: Unpack[CourtyardCollectionAttributesStreamParams]) -> BinaryIO: ...
    @overload
    def collection_attributes(self, **params: Unpack[CourtyardCollectionAttributesTextResponseParams]) -> str: ...
    @overload
    def collection_attributes(self, **params: Unpack[CourtyardCollectionAttributesDefaultParams]) -> CourtyardCollectionAttributesResponse: ...
    @overload
    def events(self, **params: Unpack[CourtyardEventsStreamParams]) -> BinaryIO: ...
    @overload
    def events(self, **params: Unpack[CourtyardEventsTextResponseParams]) -> str: ...
    @overload
    def events(self, **params: Unpack[CourtyardEventsDefaultParams]) -> CourtyardEventsResponse: ...
    @overload
    def event(self, **params: Unpack[CourtyardEventStreamParams]) -> BinaryIO: ...
    @overload
    def event(self, **params: Unpack[CourtyardEventTextResponseParams]) -> str: ...
    @overload
    def event(self, **params: Unpack[CourtyardEventDefaultParams]) -> CourtyardEventResponse: ...
    @overload
    def leaderboard(self, **params: Unpack[CourtyardLeaderboardStreamParams]) -> BinaryIO: ...
    @overload
    def leaderboard(self, **params: Unpack[CourtyardLeaderboardTextResponseParams]) -> str: ...
    @overload
    def leaderboard(self, **params: Unpack[CourtyardLeaderboardDefaultParams]) -> CourtyardLeaderboardResponse: ...
    @overload
    def market(self, **params: Unpack[CourtyardMarketStreamParams]) -> BinaryIO: ...
    @overload
    def market(self, **params: Unpack[CourtyardMarketTextResponseParams]) -> str: ...
    @overload
    def market(self, **params: Unpack[CourtyardMarketDefaultParams]) -> CourtyardMarketResponse: ...
    @overload
    def activity(self, **params: Unpack[CourtyardActivityStreamParams]) -> BinaryIO: ...
    @overload
    def activity(self, **params: Unpack[CourtyardActivityTextResponseParams]) -> str: ...
    @overload
    def activity(self, **params: Unpack[CourtyardActivityDefaultParams]) -> CourtyardActivityResponse: ...
    @overload
    def market_facet_values(self, **params: Unpack[CourtyardMarketFacetValuesStreamParams]) -> BinaryIO: ...
    @overload
    def market_facet_values(self, **params: Unpack[CourtyardMarketFacetValuesTextResponseParams]) -> str: ...
    @overload
    def market_facet_values(self, **params: Unpack[CourtyardMarketFacetValuesDefaultParams]) -> CourtyardMarketFacetValuesResponse: ...
    @overload
    def recently_listed(self, **params: Unpack[CourtyardRecentlyListedStreamParams]) -> BinaryIO: ...
    @overload
    def recently_listed(self, **params: Unpack[CourtyardRecentlyListedTextResponseParams]) -> str: ...
    @overload
    def recently_listed(self, **params: Unpack[CourtyardRecentlyListedDefaultParams]) -> CourtyardRecentlyListedResponse: ...
    @overload
    def market_search(self, **params: Unpack[CourtyardMarketSearchStreamParams]) -> BinaryIO: ...
    @overload
    def market_search(self, **params: Unpack[CourtyardMarketSearchTextResponseParams]) -> str: ...
    @overload
    def market_search(self, **params: Unpack[CourtyardMarketSearchDefaultParams]) -> CourtyardMarketSearchResponse: ...
    @overload
    def transaction(self, **params: Unpack[CourtyardTransactionStreamParams]) -> BinaryIO: ...
    @overload
    def transaction(self, **params: Unpack[CourtyardTransactionTextResponseParams]) -> str: ...
    @overload
    def transaction(self, **params: Unpack[CourtyardTransactionDefaultParams]) -> CourtyardTransactionResponse: ...
    @overload
    def packs(self, **params: Unpack[CourtyardPacksStreamParams]) -> BinaryIO: ...
    @overload
    def packs(self, **params: Unpack[CourtyardPacksTextResponseParams]) -> str: ...
    @overload
    def packs(self, **params: Unpack[CourtyardPacksDefaultParams]) -> CourtyardPacksResponse: ...
    @overload
    def pack_catalog(self, **params: Unpack[CourtyardPackCatalogStreamParams]) -> BinaryIO: ...
    @overload
    def pack_catalog(self, **params: Unpack[CourtyardPackCatalogTextResponseParams]) -> str: ...
    @overload
    def pack_catalog(self, **params: Unpack[CourtyardPackCatalogDefaultParams]) -> CourtyardPackCatalogResponse: ...
    @overload
    def pack(self, **params: Unpack[CourtyardPackStreamParams]) -> BinaryIO: ...
    @overload
    def pack(self, **params: Unpack[CourtyardPackTextResponseParams]) -> str: ...
    @overload
    def pack(self, **params: Unpack[CourtyardPackDefaultParams]) -> CourtyardPackResponse: ...
    @overload
    def pack_pulls(self, **params: Unpack[CourtyardPackPullsStreamParams]) -> BinaryIO: ...
    @overload
    def pack_pulls(self, **params: Unpack[CourtyardPackPullsTextResponseParams]) -> str: ...
    @overload
    def pack_pulls(self, **params: Unpack[CourtyardPackPullsDefaultParams]) -> CourtyardPackPullsResponse: ...
    @overload
    def pack_stock(self, **params: Unpack[CourtyardPackStockStreamParams]) -> BinaryIO: ...
    @overload
    def pack_stock(self, **params: Unpack[CourtyardPackStockTextResponseParams]) -> str: ...
    @overload
    def pack_stock(self, **params: Unpack[CourtyardPackStockDefaultParams]) -> CourtyardPackStockResponse: ...
    @overload
    def price_guide(self, **params: Unpack[CourtyardPriceGuideStreamParams]) -> BinaryIO: ...
    @overload
    def price_guide(self, **params: Unpack[CourtyardPriceGuideTextResponseParams]) -> str: ...
    @overload
    def price_guide(self, **params: Unpack[CourtyardPriceGuideDefaultParams]) -> CourtyardPriceGuideResponse: ...
    @overload
    def price_card(self, **params: Unpack[CourtyardPriceCardStreamParams]) -> BinaryIO: ...
    @overload
    def price_card(self, **params: Unpack[CourtyardPriceCardTextResponseParams]) -> str: ...
    @overload
    def price_card(self, **params: Unpack[CourtyardPriceCardDefaultParams]) -> CourtyardPriceCardResponse: ...
    @overload
    def price_categories(self, **params: Unpack[CourtyardPriceCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def price_categories(self, **params: Unpack[CourtyardPriceCategoriesTextResponseParams]) -> str: ...
    @overload
    def price_categories(self, **params: Unpack[CourtyardPriceCategoriesDefaultParams]) -> CourtyardPriceCategoriesResponse: ...
    @overload
    def price_category(self, **params: Unpack[CourtyardPriceCategoryStreamParams]) -> BinaryIO: ...
    @overload
    def price_category(self, **params: Unpack[CourtyardPriceCategoryTextResponseParams]) -> str: ...
    @overload
    def price_category(self, **params: Unpack[CourtyardPriceCategoryDefaultParams]) -> CourtyardPriceCategoryResponse: ...
    @overload
    def price_search(self, **params: Unpack[CourtyardPriceSearchStreamParams]) -> BinaryIO: ...
    @overload
    def price_search(self, **params: Unpack[CourtyardPriceSearchTextResponseParams]) -> str: ...
    @overload
    def price_search(self, **params: Unpack[CourtyardPriceSearchDefaultParams]) -> CourtyardPriceSearchResponse: ...
    @overload
    def price_set(self, **params: Unpack[CourtyardPriceSetStreamParams]) -> BinaryIO: ...
    @overload
    def price_set(self, **params: Unpack[CourtyardPriceSetTextResponseParams]) -> str: ...
    @overload
    def price_set(self, **params: Unpack[CourtyardPriceSetDefaultParams]) -> CourtyardPriceSetResponse: ...
    @overload
    def price_sets(self, **params: Unpack[CourtyardPriceSetsStreamParams]) -> BinaryIO: ...
    @overload
    def price_sets(self, **params: Unpack[CourtyardPriceSetsTextResponseParams]) -> str: ...
    @overload
    def price_sets(self, **params: Unpack[CourtyardPriceSetsDefaultParams]) -> CourtyardPriceSetsResponse: ...
    @overload
    def recent_pulls(self, **params: Unpack[CourtyardRecentPullsStreamParams]) -> BinaryIO: ...
    @overload
    def recent_pulls(self, **params: Unpack[CourtyardRecentPullsTextResponseParams]) -> str: ...
    @overload
    def recent_pulls(self, **params: Unpack[CourtyardRecentPullsDefaultParams]) -> CourtyardRecentPullsResponse: ...
    @overload
    def user(self, **params: Unpack[CourtyardUserStreamParams]) -> BinaryIO: ...
    @overload
    def user(self, **params: Unpack[CourtyardUserTextResponseParams]) -> str: ...
    @overload
    def user(self, **params: Unpack[CourtyardUserDefaultParams]) -> CourtyardUserResponse: ...

OperationId = Literal[
    'courtyard-asset',
    'courtyard-asset-estimate',
    'courtyard-asset-transactions',
    'courtyard-ownership',
    'courtyard-collection-attributes',
    'courtyard-events',
    'courtyard-event',
    'courtyard-leaderboard',
    'courtyard-market',
    'courtyard-activity',
    'courtyard-market-facet-values',
    'courtyard-recently-listed',
    'courtyard-market-search',
    'courtyard-transaction',
    'courtyard-packs',
    'courtyard-pack-catalog',
    'courtyard-pack',
    'courtyard-pack-pulls',
    'courtyard-pack-stock',
    'courtyard-price-guide',
    'courtyard-price-card',
    'courtyard-price-categories',
    'courtyard-price-category',
    'courtyard-price-search',
    'courtyard-price-set',
    'courtyard-price-sets',
    'courtyard-recent-pulls',
    'courtyard-user',
]

class CrawloraClient:
    courtyard: CourtyardGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['courtyard-asset'],
        params: CourtyardAssetParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CourtyardAssetResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['courtyard-asset-estimate'],
        params: CourtyardAssetEstimateParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CourtyardAssetEstimateResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['courtyard-asset-transactions'],
        params: CourtyardAssetTransactionsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CourtyardAssetTransactionsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['courtyard-ownership'],
        params: CourtyardOwnershipParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CourtyardOwnershipResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['courtyard-collection-attributes'],
        params: CourtyardCollectionAttributesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CourtyardCollectionAttributesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['courtyard-events'],
        params: CourtyardEventsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CourtyardEventsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['courtyard-event'],
        params: CourtyardEventParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CourtyardEventResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['courtyard-leaderboard'],
        params: CourtyardLeaderboardParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CourtyardLeaderboardResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['courtyard-market'],
        params: CourtyardMarketParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CourtyardMarketResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['courtyard-activity'],
        params: CourtyardActivityParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CourtyardActivityResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['courtyard-market-facet-values'],
        params: CourtyardMarketFacetValuesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CourtyardMarketFacetValuesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['courtyard-recently-listed'],
        params: CourtyardRecentlyListedParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CourtyardRecentlyListedResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['courtyard-market-search'],
        params: CourtyardMarketSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CourtyardMarketSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['courtyard-transaction'],
        params: CourtyardTransactionParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CourtyardTransactionResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['courtyard-packs'],
        params: CourtyardPacksParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CourtyardPacksResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['courtyard-pack-catalog'],
        params: CourtyardPackCatalogParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CourtyardPackCatalogResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['courtyard-pack'],
        params: CourtyardPackParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CourtyardPackResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['courtyard-pack-pulls'],
        params: CourtyardPackPullsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CourtyardPackPullsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['courtyard-pack-stock'],
        params: CourtyardPackStockParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CourtyardPackStockResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['courtyard-price-guide'],
        params: CourtyardPriceGuideParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CourtyardPriceGuideResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['courtyard-price-card'],
        params: CourtyardPriceCardParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CourtyardPriceCardResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['courtyard-price-categories'],
        params: CourtyardPriceCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CourtyardPriceCategoriesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['courtyard-price-category'],
        params: CourtyardPriceCategoryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CourtyardPriceCategoryResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['courtyard-price-search'],
        params: CourtyardPriceSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CourtyardPriceSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['courtyard-price-set'],
        params: CourtyardPriceSetParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CourtyardPriceSetResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['courtyard-price-sets'],
        params: CourtyardPriceSetsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CourtyardPriceSetsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['courtyard-recent-pulls'],
        params: CourtyardRecentPullsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CourtyardRecentPullsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['courtyard-user'],
        params: CourtyardUserParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CourtyardUserResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['courtyard-asset'],
        params: CourtyardAssetParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CourtyardAssetResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['courtyard-asset-estimate'],
        params: CourtyardAssetEstimateParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CourtyardAssetEstimateResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['courtyard-asset-transactions'],
        params: CourtyardAssetTransactionsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CourtyardAssetTransactionsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['courtyard-ownership'],
        params: CourtyardOwnershipParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CourtyardOwnershipResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['courtyard-collection-attributes'],
        params: CourtyardCollectionAttributesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CourtyardCollectionAttributesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['courtyard-events'],
        params: CourtyardEventsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CourtyardEventsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['courtyard-event'],
        params: CourtyardEventParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CourtyardEventResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['courtyard-leaderboard'],
        params: CourtyardLeaderboardParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CourtyardLeaderboardResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['courtyard-market'],
        params: CourtyardMarketParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CourtyardMarketResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['courtyard-activity'],
        params: CourtyardActivityParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CourtyardActivityResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['courtyard-market-facet-values'],
        params: CourtyardMarketFacetValuesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CourtyardMarketFacetValuesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['courtyard-recently-listed'],
        params: CourtyardRecentlyListedParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CourtyardRecentlyListedResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['courtyard-market-search'],
        params: CourtyardMarketSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CourtyardMarketSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['courtyard-transaction'],
        params: CourtyardTransactionParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CourtyardTransactionResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['courtyard-packs'],
        params: CourtyardPacksParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CourtyardPacksResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['courtyard-pack-catalog'],
        params: CourtyardPackCatalogParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CourtyardPackCatalogResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['courtyard-pack'],
        params: CourtyardPackParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CourtyardPackResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['courtyard-pack-pulls'],
        params: CourtyardPackPullsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CourtyardPackPullsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['courtyard-pack-stock'],
        params: CourtyardPackStockParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CourtyardPackStockResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['courtyard-price-guide'],
        params: CourtyardPriceGuideParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CourtyardPriceGuideResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['courtyard-price-card'],
        params: CourtyardPriceCardParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CourtyardPriceCardResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['courtyard-price-categories'],
        params: CourtyardPriceCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CourtyardPriceCategoriesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['courtyard-price-category'],
        params: CourtyardPriceCategoryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CourtyardPriceCategoryResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['courtyard-price-search'],
        params: CourtyardPriceSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CourtyardPriceSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['courtyard-price-set'],
        params: CourtyardPriceSetParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CourtyardPriceSetResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['courtyard-price-sets'],
        params: CourtyardPriceSetsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CourtyardPriceSetsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['courtyard-recent-pulls'],
        params: CourtyardRecentPullsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CourtyardRecentPullsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['courtyard-user'],
        params: CourtyardUserParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CourtyardUserResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class CourtyardClient(CrawloraClient):
    def __enter__(self) -> CourtyardClient: ...
    @overload
    def asset(self, **params: Unpack[CourtyardAssetStreamParams]) -> BinaryIO: ...
    @overload
    def asset(self, **params: Unpack[CourtyardAssetTextResponseParams]) -> str: ...
    @overload
    def asset(self, **params: Unpack[CourtyardAssetDefaultParams]) -> CourtyardAssetResponse: ...
    @overload
    def asset_estimate(self, **params: Unpack[CourtyardAssetEstimateStreamParams]) -> BinaryIO: ...
    @overload
    def asset_estimate(self, **params: Unpack[CourtyardAssetEstimateTextResponseParams]) -> str: ...
    @overload
    def asset_estimate(self, **params: Unpack[CourtyardAssetEstimateDefaultParams]) -> CourtyardAssetEstimateResponse: ...
    @overload
    def asset_transactions(self, **params: Unpack[CourtyardAssetTransactionsStreamParams]) -> BinaryIO: ...
    @overload
    def asset_transactions(self, **params: Unpack[CourtyardAssetTransactionsTextResponseParams]) -> str: ...
    @overload
    def asset_transactions(self, **params: Unpack[CourtyardAssetTransactionsDefaultParams]) -> CourtyardAssetTransactionsResponse: ...
    @overload
    def ownership(self, **params: Unpack[CourtyardOwnershipStreamParams]) -> BinaryIO: ...
    @overload
    def ownership(self, **params: Unpack[CourtyardOwnershipTextResponseParams]) -> str: ...
    @overload
    def ownership(self, **params: Unpack[CourtyardOwnershipDefaultParams]) -> CourtyardOwnershipResponse: ...
    @overload
    def collection_attributes(self, **params: Unpack[CourtyardCollectionAttributesStreamParams]) -> BinaryIO: ...
    @overload
    def collection_attributes(self, **params: Unpack[CourtyardCollectionAttributesTextResponseParams]) -> str: ...
    @overload
    def collection_attributes(self, **params: Unpack[CourtyardCollectionAttributesDefaultParams]) -> CourtyardCollectionAttributesResponse: ...
    @overload
    def events(self, **params: Unpack[CourtyardEventsStreamParams]) -> BinaryIO: ...
    @overload
    def events(self, **params: Unpack[CourtyardEventsTextResponseParams]) -> str: ...
    @overload
    def events(self, **params: Unpack[CourtyardEventsDefaultParams]) -> CourtyardEventsResponse: ...
    @overload
    def event(self, **params: Unpack[CourtyardEventStreamParams]) -> BinaryIO: ...
    @overload
    def event(self, **params: Unpack[CourtyardEventTextResponseParams]) -> str: ...
    @overload
    def event(self, **params: Unpack[CourtyardEventDefaultParams]) -> CourtyardEventResponse: ...
    @overload
    def leaderboard(self, **params: Unpack[CourtyardLeaderboardStreamParams]) -> BinaryIO: ...
    @overload
    def leaderboard(self, **params: Unpack[CourtyardLeaderboardTextResponseParams]) -> str: ...
    @overload
    def leaderboard(self, **params: Unpack[CourtyardLeaderboardDefaultParams]) -> CourtyardLeaderboardResponse: ...
    @overload
    def market(self, **params: Unpack[CourtyardMarketStreamParams]) -> BinaryIO: ...
    @overload
    def market(self, **params: Unpack[CourtyardMarketTextResponseParams]) -> str: ...
    @overload
    def market(self, **params: Unpack[CourtyardMarketDefaultParams]) -> CourtyardMarketResponse: ...
    @overload
    def activity(self, **params: Unpack[CourtyardActivityStreamParams]) -> BinaryIO: ...
    @overload
    def activity(self, **params: Unpack[CourtyardActivityTextResponseParams]) -> str: ...
    @overload
    def activity(self, **params: Unpack[CourtyardActivityDefaultParams]) -> CourtyardActivityResponse: ...
    @overload
    def market_facet_values(self, **params: Unpack[CourtyardMarketFacetValuesStreamParams]) -> BinaryIO: ...
    @overload
    def market_facet_values(self, **params: Unpack[CourtyardMarketFacetValuesTextResponseParams]) -> str: ...
    @overload
    def market_facet_values(self, **params: Unpack[CourtyardMarketFacetValuesDefaultParams]) -> CourtyardMarketFacetValuesResponse: ...
    @overload
    def recently_listed(self, **params: Unpack[CourtyardRecentlyListedStreamParams]) -> BinaryIO: ...
    @overload
    def recently_listed(self, **params: Unpack[CourtyardRecentlyListedTextResponseParams]) -> str: ...
    @overload
    def recently_listed(self, **params: Unpack[CourtyardRecentlyListedDefaultParams]) -> CourtyardRecentlyListedResponse: ...
    @overload
    def market_search(self, **params: Unpack[CourtyardMarketSearchStreamParams]) -> BinaryIO: ...
    @overload
    def market_search(self, **params: Unpack[CourtyardMarketSearchTextResponseParams]) -> str: ...
    @overload
    def market_search(self, **params: Unpack[CourtyardMarketSearchDefaultParams]) -> CourtyardMarketSearchResponse: ...
    @overload
    def transaction(self, **params: Unpack[CourtyardTransactionStreamParams]) -> BinaryIO: ...
    @overload
    def transaction(self, **params: Unpack[CourtyardTransactionTextResponseParams]) -> str: ...
    @overload
    def transaction(self, **params: Unpack[CourtyardTransactionDefaultParams]) -> CourtyardTransactionResponse: ...
    @overload
    def packs(self, **params: Unpack[CourtyardPacksStreamParams]) -> BinaryIO: ...
    @overload
    def packs(self, **params: Unpack[CourtyardPacksTextResponseParams]) -> str: ...
    @overload
    def packs(self, **params: Unpack[CourtyardPacksDefaultParams]) -> CourtyardPacksResponse: ...
    @overload
    def pack_catalog(self, **params: Unpack[CourtyardPackCatalogStreamParams]) -> BinaryIO: ...
    @overload
    def pack_catalog(self, **params: Unpack[CourtyardPackCatalogTextResponseParams]) -> str: ...
    @overload
    def pack_catalog(self, **params: Unpack[CourtyardPackCatalogDefaultParams]) -> CourtyardPackCatalogResponse: ...
    @overload
    def pack(self, **params: Unpack[CourtyardPackStreamParams]) -> BinaryIO: ...
    @overload
    def pack(self, **params: Unpack[CourtyardPackTextResponseParams]) -> str: ...
    @overload
    def pack(self, **params: Unpack[CourtyardPackDefaultParams]) -> CourtyardPackResponse: ...
    @overload
    def pack_pulls(self, **params: Unpack[CourtyardPackPullsStreamParams]) -> BinaryIO: ...
    @overload
    def pack_pulls(self, **params: Unpack[CourtyardPackPullsTextResponseParams]) -> str: ...
    @overload
    def pack_pulls(self, **params: Unpack[CourtyardPackPullsDefaultParams]) -> CourtyardPackPullsResponse: ...
    @overload
    def pack_stock(self, **params: Unpack[CourtyardPackStockStreamParams]) -> BinaryIO: ...
    @overload
    def pack_stock(self, **params: Unpack[CourtyardPackStockTextResponseParams]) -> str: ...
    @overload
    def pack_stock(self, **params: Unpack[CourtyardPackStockDefaultParams]) -> CourtyardPackStockResponse: ...
    @overload
    def price_guide(self, **params: Unpack[CourtyardPriceGuideStreamParams]) -> BinaryIO: ...
    @overload
    def price_guide(self, **params: Unpack[CourtyardPriceGuideTextResponseParams]) -> str: ...
    @overload
    def price_guide(self, **params: Unpack[CourtyardPriceGuideDefaultParams]) -> CourtyardPriceGuideResponse: ...
    @overload
    def price_card(self, **params: Unpack[CourtyardPriceCardStreamParams]) -> BinaryIO: ...
    @overload
    def price_card(self, **params: Unpack[CourtyardPriceCardTextResponseParams]) -> str: ...
    @overload
    def price_card(self, **params: Unpack[CourtyardPriceCardDefaultParams]) -> CourtyardPriceCardResponse: ...
    @overload
    def price_categories(self, **params: Unpack[CourtyardPriceCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def price_categories(self, **params: Unpack[CourtyardPriceCategoriesTextResponseParams]) -> str: ...
    @overload
    def price_categories(self, **params: Unpack[CourtyardPriceCategoriesDefaultParams]) -> CourtyardPriceCategoriesResponse: ...
    @overload
    def price_category(self, **params: Unpack[CourtyardPriceCategoryStreamParams]) -> BinaryIO: ...
    @overload
    def price_category(self, **params: Unpack[CourtyardPriceCategoryTextResponseParams]) -> str: ...
    @overload
    def price_category(self, **params: Unpack[CourtyardPriceCategoryDefaultParams]) -> CourtyardPriceCategoryResponse: ...
    @overload
    def price_search(self, **params: Unpack[CourtyardPriceSearchStreamParams]) -> BinaryIO: ...
    @overload
    def price_search(self, **params: Unpack[CourtyardPriceSearchTextResponseParams]) -> str: ...
    @overload
    def price_search(self, **params: Unpack[CourtyardPriceSearchDefaultParams]) -> CourtyardPriceSearchResponse: ...
    @overload
    def price_set(self, **params: Unpack[CourtyardPriceSetStreamParams]) -> BinaryIO: ...
    @overload
    def price_set(self, **params: Unpack[CourtyardPriceSetTextResponseParams]) -> str: ...
    @overload
    def price_set(self, **params: Unpack[CourtyardPriceSetDefaultParams]) -> CourtyardPriceSetResponse: ...
    @overload
    def price_sets(self, **params: Unpack[CourtyardPriceSetsStreamParams]) -> BinaryIO: ...
    @overload
    def price_sets(self, **params: Unpack[CourtyardPriceSetsTextResponseParams]) -> str: ...
    @overload
    def price_sets(self, **params: Unpack[CourtyardPriceSetsDefaultParams]) -> CourtyardPriceSetsResponse: ...
    @overload
    def recent_pulls(self, **params: Unpack[CourtyardRecentPullsStreamParams]) -> BinaryIO: ...
    @overload
    def recent_pulls(self, **params: Unpack[CourtyardRecentPullsTextResponseParams]) -> str: ...
    @overload
    def recent_pulls(self, **params: Unpack[CourtyardRecentPullsDefaultParams]) -> CourtyardRecentPullsResponse: ...
    @overload
    def user(self, **params: Unpack[CourtyardUserStreamParams]) -> BinaryIO: ...
    @overload
    def user(self, **params: Unpack[CourtyardUserTextResponseParams]) -> str: ...
    @overload
    def user(self, **params: Unpack[CourtyardUserDefaultParams]) -> CourtyardUserResponse: ...

class AsyncCourtyardClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncCourtyardClient: ...
    courtyard: _AsyncCourtyardGroup
    @overload
    async def asset(self, **params: Unpack[CourtyardAssetStreamParams]) -> BinaryIO: ...
    @overload
    async def asset(self, **params: Unpack[CourtyardAssetTextResponseParams]) -> str: ...
    @overload
    async def asset(self, **params: Unpack[CourtyardAssetDefaultParams]) -> CourtyardAssetResponse: ...
    @overload
    async def asset_estimate(self, **params: Unpack[CourtyardAssetEstimateStreamParams]) -> BinaryIO: ...
    @overload
    async def asset_estimate(self, **params: Unpack[CourtyardAssetEstimateTextResponseParams]) -> str: ...
    @overload
    async def asset_estimate(self, **params: Unpack[CourtyardAssetEstimateDefaultParams]) -> CourtyardAssetEstimateResponse: ...
    @overload
    async def asset_transactions(self, **params: Unpack[CourtyardAssetTransactionsStreamParams]) -> BinaryIO: ...
    @overload
    async def asset_transactions(self, **params: Unpack[CourtyardAssetTransactionsTextResponseParams]) -> str: ...
    @overload
    async def asset_transactions(self, **params: Unpack[CourtyardAssetTransactionsDefaultParams]) -> CourtyardAssetTransactionsResponse: ...
    @overload
    async def ownership(self, **params: Unpack[CourtyardOwnershipStreamParams]) -> BinaryIO: ...
    @overload
    async def ownership(self, **params: Unpack[CourtyardOwnershipTextResponseParams]) -> str: ...
    @overload
    async def ownership(self, **params: Unpack[CourtyardOwnershipDefaultParams]) -> CourtyardOwnershipResponse: ...
    @overload
    async def collection_attributes(self, **params: Unpack[CourtyardCollectionAttributesStreamParams]) -> BinaryIO: ...
    @overload
    async def collection_attributes(self, **params: Unpack[CourtyardCollectionAttributesTextResponseParams]) -> str: ...
    @overload
    async def collection_attributes(self, **params: Unpack[CourtyardCollectionAttributesDefaultParams]) -> CourtyardCollectionAttributesResponse: ...
    @overload
    async def events(self, **params: Unpack[CourtyardEventsStreamParams]) -> BinaryIO: ...
    @overload
    async def events(self, **params: Unpack[CourtyardEventsTextResponseParams]) -> str: ...
    @overload
    async def events(self, **params: Unpack[CourtyardEventsDefaultParams]) -> CourtyardEventsResponse: ...
    @overload
    async def event(self, **params: Unpack[CourtyardEventStreamParams]) -> BinaryIO: ...
    @overload
    async def event(self, **params: Unpack[CourtyardEventTextResponseParams]) -> str: ...
    @overload
    async def event(self, **params: Unpack[CourtyardEventDefaultParams]) -> CourtyardEventResponse: ...
    @overload
    async def leaderboard(self, **params: Unpack[CourtyardLeaderboardStreamParams]) -> BinaryIO: ...
    @overload
    async def leaderboard(self, **params: Unpack[CourtyardLeaderboardTextResponseParams]) -> str: ...
    @overload
    async def leaderboard(self, **params: Unpack[CourtyardLeaderboardDefaultParams]) -> CourtyardLeaderboardResponse: ...
    @overload
    async def market(self, **params: Unpack[CourtyardMarketStreamParams]) -> BinaryIO: ...
    @overload
    async def market(self, **params: Unpack[CourtyardMarketTextResponseParams]) -> str: ...
    @overload
    async def market(self, **params: Unpack[CourtyardMarketDefaultParams]) -> CourtyardMarketResponse: ...
    @overload
    async def activity(self, **params: Unpack[CourtyardActivityStreamParams]) -> BinaryIO: ...
    @overload
    async def activity(self, **params: Unpack[CourtyardActivityTextResponseParams]) -> str: ...
    @overload
    async def activity(self, **params: Unpack[CourtyardActivityDefaultParams]) -> CourtyardActivityResponse: ...
    @overload
    async def market_facet_values(self, **params: Unpack[CourtyardMarketFacetValuesStreamParams]) -> BinaryIO: ...
    @overload
    async def market_facet_values(self, **params: Unpack[CourtyardMarketFacetValuesTextResponseParams]) -> str: ...
    @overload
    async def market_facet_values(self, **params: Unpack[CourtyardMarketFacetValuesDefaultParams]) -> CourtyardMarketFacetValuesResponse: ...
    @overload
    async def recently_listed(self, **params: Unpack[CourtyardRecentlyListedStreamParams]) -> BinaryIO: ...
    @overload
    async def recently_listed(self, **params: Unpack[CourtyardRecentlyListedTextResponseParams]) -> str: ...
    @overload
    async def recently_listed(self, **params: Unpack[CourtyardRecentlyListedDefaultParams]) -> CourtyardRecentlyListedResponse: ...
    @overload
    async def market_search(self, **params: Unpack[CourtyardMarketSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def market_search(self, **params: Unpack[CourtyardMarketSearchTextResponseParams]) -> str: ...
    @overload
    async def market_search(self, **params: Unpack[CourtyardMarketSearchDefaultParams]) -> CourtyardMarketSearchResponse: ...
    @overload
    async def transaction(self, **params: Unpack[CourtyardTransactionStreamParams]) -> BinaryIO: ...
    @overload
    async def transaction(self, **params: Unpack[CourtyardTransactionTextResponseParams]) -> str: ...
    @overload
    async def transaction(self, **params: Unpack[CourtyardTransactionDefaultParams]) -> CourtyardTransactionResponse: ...
    @overload
    async def packs(self, **params: Unpack[CourtyardPacksStreamParams]) -> BinaryIO: ...
    @overload
    async def packs(self, **params: Unpack[CourtyardPacksTextResponseParams]) -> str: ...
    @overload
    async def packs(self, **params: Unpack[CourtyardPacksDefaultParams]) -> CourtyardPacksResponse: ...
    @overload
    async def pack_catalog(self, **params: Unpack[CourtyardPackCatalogStreamParams]) -> BinaryIO: ...
    @overload
    async def pack_catalog(self, **params: Unpack[CourtyardPackCatalogTextResponseParams]) -> str: ...
    @overload
    async def pack_catalog(self, **params: Unpack[CourtyardPackCatalogDefaultParams]) -> CourtyardPackCatalogResponse: ...
    @overload
    async def pack(self, **params: Unpack[CourtyardPackStreamParams]) -> BinaryIO: ...
    @overload
    async def pack(self, **params: Unpack[CourtyardPackTextResponseParams]) -> str: ...
    @overload
    async def pack(self, **params: Unpack[CourtyardPackDefaultParams]) -> CourtyardPackResponse: ...
    @overload
    async def pack_pulls(self, **params: Unpack[CourtyardPackPullsStreamParams]) -> BinaryIO: ...
    @overload
    async def pack_pulls(self, **params: Unpack[CourtyardPackPullsTextResponseParams]) -> str: ...
    @overload
    async def pack_pulls(self, **params: Unpack[CourtyardPackPullsDefaultParams]) -> CourtyardPackPullsResponse: ...
    @overload
    async def pack_stock(self, **params: Unpack[CourtyardPackStockStreamParams]) -> BinaryIO: ...
    @overload
    async def pack_stock(self, **params: Unpack[CourtyardPackStockTextResponseParams]) -> str: ...
    @overload
    async def pack_stock(self, **params: Unpack[CourtyardPackStockDefaultParams]) -> CourtyardPackStockResponse: ...
    @overload
    async def price_guide(self, **params: Unpack[CourtyardPriceGuideStreamParams]) -> BinaryIO: ...
    @overload
    async def price_guide(self, **params: Unpack[CourtyardPriceGuideTextResponseParams]) -> str: ...
    @overload
    async def price_guide(self, **params: Unpack[CourtyardPriceGuideDefaultParams]) -> CourtyardPriceGuideResponse: ...
    @overload
    async def price_card(self, **params: Unpack[CourtyardPriceCardStreamParams]) -> BinaryIO: ...
    @overload
    async def price_card(self, **params: Unpack[CourtyardPriceCardTextResponseParams]) -> str: ...
    @overload
    async def price_card(self, **params: Unpack[CourtyardPriceCardDefaultParams]) -> CourtyardPriceCardResponse: ...
    @overload
    async def price_categories(self, **params: Unpack[CourtyardPriceCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def price_categories(self, **params: Unpack[CourtyardPriceCategoriesTextResponseParams]) -> str: ...
    @overload
    async def price_categories(self, **params: Unpack[CourtyardPriceCategoriesDefaultParams]) -> CourtyardPriceCategoriesResponse: ...
    @overload
    async def price_category(self, **params: Unpack[CourtyardPriceCategoryStreamParams]) -> BinaryIO: ...
    @overload
    async def price_category(self, **params: Unpack[CourtyardPriceCategoryTextResponseParams]) -> str: ...
    @overload
    async def price_category(self, **params: Unpack[CourtyardPriceCategoryDefaultParams]) -> CourtyardPriceCategoryResponse: ...
    @overload
    async def price_search(self, **params: Unpack[CourtyardPriceSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def price_search(self, **params: Unpack[CourtyardPriceSearchTextResponseParams]) -> str: ...
    @overload
    async def price_search(self, **params: Unpack[CourtyardPriceSearchDefaultParams]) -> CourtyardPriceSearchResponse: ...
    @overload
    async def price_set(self, **params: Unpack[CourtyardPriceSetStreamParams]) -> BinaryIO: ...
    @overload
    async def price_set(self, **params: Unpack[CourtyardPriceSetTextResponseParams]) -> str: ...
    @overload
    async def price_set(self, **params: Unpack[CourtyardPriceSetDefaultParams]) -> CourtyardPriceSetResponse: ...
    @overload
    async def price_sets(self, **params: Unpack[CourtyardPriceSetsStreamParams]) -> BinaryIO: ...
    @overload
    async def price_sets(self, **params: Unpack[CourtyardPriceSetsTextResponseParams]) -> str: ...
    @overload
    async def price_sets(self, **params: Unpack[CourtyardPriceSetsDefaultParams]) -> CourtyardPriceSetsResponse: ...
    @overload
    async def recent_pulls(self, **params: Unpack[CourtyardRecentPullsStreamParams]) -> BinaryIO: ...
    @overload
    async def recent_pulls(self, **params: Unpack[CourtyardRecentPullsTextResponseParams]) -> str: ...
    @overload
    async def recent_pulls(self, **params: Unpack[CourtyardRecentPullsDefaultParams]) -> CourtyardRecentPullsResponse: ...
    @overload
    async def user(self, **params: Unpack[CourtyardUserStreamParams]) -> BinaryIO: ...
    @overload
    async def user(self, **params: Unpack[CourtyardUserTextResponseParams]) -> str: ...
    @overload
    async def user(self, **params: Unpack[CourtyardUserDefaultParams]) -> CourtyardUserResponse: ...

class _AsyncCourtyardGroup:
    @overload
    async def asset(self, **params: Unpack[CourtyardAssetStreamParams]) -> BinaryIO: ...
    @overload
    async def asset(self, **params: Unpack[CourtyardAssetTextResponseParams]) -> str: ...
    @overload
    async def asset(self, **params: Unpack[CourtyardAssetDefaultParams]) -> CourtyardAssetResponse: ...
    @overload
    async def asset_estimate(self, **params: Unpack[CourtyardAssetEstimateStreamParams]) -> BinaryIO: ...
    @overload
    async def asset_estimate(self, **params: Unpack[CourtyardAssetEstimateTextResponseParams]) -> str: ...
    @overload
    async def asset_estimate(self, **params: Unpack[CourtyardAssetEstimateDefaultParams]) -> CourtyardAssetEstimateResponse: ...
    @overload
    async def asset_transactions(self, **params: Unpack[CourtyardAssetTransactionsStreamParams]) -> BinaryIO: ...
    @overload
    async def asset_transactions(self, **params: Unpack[CourtyardAssetTransactionsTextResponseParams]) -> str: ...
    @overload
    async def asset_transactions(self, **params: Unpack[CourtyardAssetTransactionsDefaultParams]) -> CourtyardAssetTransactionsResponse: ...
    @overload
    async def ownership(self, **params: Unpack[CourtyardOwnershipStreamParams]) -> BinaryIO: ...
    @overload
    async def ownership(self, **params: Unpack[CourtyardOwnershipTextResponseParams]) -> str: ...
    @overload
    async def ownership(self, **params: Unpack[CourtyardOwnershipDefaultParams]) -> CourtyardOwnershipResponse: ...
    @overload
    async def collection_attributes(self, **params: Unpack[CourtyardCollectionAttributesStreamParams]) -> BinaryIO: ...
    @overload
    async def collection_attributes(self, **params: Unpack[CourtyardCollectionAttributesTextResponseParams]) -> str: ...
    @overload
    async def collection_attributes(self, **params: Unpack[CourtyardCollectionAttributesDefaultParams]) -> CourtyardCollectionAttributesResponse: ...
    @overload
    async def events(self, **params: Unpack[CourtyardEventsStreamParams]) -> BinaryIO: ...
    @overload
    async def events(self, **params: Unpack[CourtyardEventsTextResponseParams]) -> str: ...
    @overload
    async def events(self, **params: Unpack[CourtyardEventsDefaultParams]) -> CourtyardEventsResponse: ...
    @overload
    async def event(self, **params: Unpack[CourtyardEventStreamParams]) -> BinaryIO: ...
    @overload
    async def event(self, **params: Unpack[CourtyardEventTextResponseParams]) -> str: ...
    @overload
    async def event(self, **params: Unpack[CourtyardEventDefaultParams]) -> CourtyardEventResponse: ...
    @overload
    async def leaderboard(self, **params: Unpack[CourtyardLeaderboardStreamParams]) -> BinaryIO: ...
    @overload
    async def leaderboard(self, **params: Unpack[CourtyardLeaderboardTextResponseParams]) -> str: ...
    @overload
    async def leaderboard(self, **params: Unpack[CourtyardLeaderboardDefaultParams]) -> CourtyardLeaderboardResponse: ...
    @overload
    async def market(self, **params: Unpack[CourtyardMarketStreamParams]) -> BinaryIO: ...
    @overload
    async def market(self, **params: Unpack[CourtyardMarketTextResponseParams]) -> str: ...
    @overload
    async def market(self, **params: Unpack[CourtyardMarketDefaultParams]) -> CourtyardMarketResponse: ...
    @overload
    async def activity(self, **params: Unpack[CourtyardActivityStreamParams]) -> BinaryIO: ...
    @overload
    async def activity(self, **params: Unpack[CourtyardActivityTextResponseParams]) -> str: ...
    @overload
    async def activity(self, **params: Unpack[CourtyardActivityDefaultParams]) -> CourtyardActivityResponse: ...
    @overload
    async def market_facet_values(self, **params: Unpack[CourtyardMarketFacetValuesStreamParams]) -> BinaryIO: ...
    @overload
    async def market_facet_values(self, **params: Unpack[CourtyardMarketFacetValuesTextResponseParams]) -> str: ...
    @overload
    async def market_facet_values(self, **params: Unpack[CourtyardMarketFacetValuesDefaultParams]) -> CourtyardMarketFacetValuesResponse: ...
    @overload
    async def recently_listed(self, **params: Unpack[CourtyardRecentlyListedStreamParams]) -> BinaryIO: ...
    @overload
    async def recently_listed(self, **params: Unpack[CourtyardRecentlyListedTextResponseParams]) -> str: ...
    @overload
    async def recently_listed(self, **params: Unpack[CourtyardRecentlyListedDefaultParams]) -> CourtyardRecentlyListedResponse: ...
    @overload
    async def market_search(self, **params: Unpack[CourtyardMarketSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def market_search(self, **params: Unpack[CourtyardMarketSearchTextResponseParams]) -> str: ...
    @overload
    async def market_search(self, **params: Unpack[CourtyardMarketSearchDefaultParams]) -> CourtyardMarketSearchResponse: ...
    @overload
    async def transaction(self, **params: Unpack[CourtyardTransactionStreamParams]) -> BinaryIO: ...
    @overload
    async def transaction(self, **params: Unpack[CourtyardTransactionTextResponseParams]) -> str: ...
    @overload
    async def transaction(self, **params: Unpack[CourtyardTransactionDefaultParams]) -> CourtyardTransactionResponse: ...
    @overload
    async def packs(self, **params: Unpack[CourtyardPacksStreamParams]) -> BinaryIO: ...
    @overload
    async def packs(self, **params: Unpack[CourtyardPacksTextResponseParams]) -> str: ...
    @overload
    async def packs(self, **params: Unpack[CourtyardPacksDefaultParams]) -> CourtyardPacksResponse: ...
    @overload
    async def pack_catalog(self, **params: Unpack[CourtyardPackCatalogStreamParams]) -> BinaryIO: ...
    @overload
    async def pack_catalog(self, **params: Unpack[CourtyardPackCatalogTextResponseParams]) -> str: ...
    @overload
    async def pack_catalog(self, **params: Unpack[CourtyardPackCatalogDefaultParams]) -> CourtyardPackCatalogResponse: ...
    @overload
    async def pack(self, **params: Unpack[CourtyardPackStreamParams]) -> BinaryIO: ...
    @overload
    async def pack(self, **params: Unpack[CourtyardPackTextResponseParams]) -> str: ...
    @overload
    async def pack(self, **params: Unpack[CourtyardPackDefaultParams]) -> CourtyardPackResponse: ...
    @overload
    async def pack_pulls(self, **params: Unpack[CourtyardPackPullsStreamParams]) -> BinaryIO: ...
    @overload
    async def pack_pulls(self, **params: Unpack[CourtyardPackPullsTextResponseParams]) -> str: ...
    @overload
    async def pack_pulls(self, **params: Unpack[CourtyardPackPullsDefaultParams]) -> CourtyardPackPullsResponse: ...
    @overload
    async def pack_stock(self, **params: Unpack[CourtyardPackStockStreamParams]) -> BinaryIO: ...
    @overload
    async def pack_stock(self, **params: Unpack[CourtyardPackStockTextResponseParams]) -> str: ...
    @overload
    async def pack_stock(self, **params: Unpack[CourtyardPackStockDefaultParams]) -> CourtyardPackStockResponse: ...
    @overload
    async def price_guide(self, **params: Unpack[CourtyardPriceGuideStreamParams]) -> BinaryIO: ...
    @overload
    async def price_guide(self, **params: Unpack[CourtyardPriceGuideTextResponseParams]) -> str: ...
    @overload
    async def price_guide(self, **params: Unpack[CourtyardPriceGuideDefaultParams]) -> CourtyardPriceGuideResponse: ...
    @overload
    async def price_card(self, **params: Unpack[CourtyardPriceCardStreamParams]) -> BinaryIO: ...
    @overload
    async def price_card(self, **params: Unpack[CourtyardPriceCardTextResponseParams]) -> str: ...
    @overload
    async def price_card(self, **params: Unpack[CourtyardPriceCardDefaultParams]) -> CourtyardPriceCardResponse: ...
    @overload
    async def price_categories(self, **params: Unpack[CourtyardPriceCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def price_categories(self, **params: Unpack[CourtyardPriceCategoriesTextResponseParams]) -> str: ...
    @overload
    async def price_categories(self, **params: Unpack[CourtyardPriceCategoriesDefaultParams]) -> CourtyardPriceCategoriesResponse: ...
    @overload
    async def price_category(self, **params: Unpack[CourtyardPriceCategoryStreamParams]) -> BinaryIO: ...
    @overload
    async def price_category(self, **params: Unpack[CourtyardPriceCategoryTextResponseParams]) -> str: ...
    @overload
    async def price_category(self, **params: Unpack[CourtyardPriceCategoryDefaultParams]) -> CourtyardPriceCategoryResponse: ...
    @overload
    async def price_search(self, **params: Unpack[CourtyardPriceSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def price_search(self, **params: Unpack[CourtyardPriceSearchTextResponseParams]) -> str: ...
    @overload
    async def price_search(self, **params: Unpack[CourtyardPriceSearchDefaultParams]) -> CourtyardPriceSearchResponse: ...
    @overload
    async def price_set(self, **params: Unpack[CourtyardPriceSetStreamParams]) -> BinaryIO: ...
    @overload
    async def price_set(self, **params: Unpack[CourtyardPriceSetTextResponseParams]) -> str: ...
    @overload
    async def price_set(self, **params: Unpack[CourtyardPriceSetDefaultParams]) -> CourtyardPriceSetResponse: ...
    @overload
    async def price_sets(self, **params: Unpack[CourtyardPriceSetsStreamParams]) -> BinaryIO: ...
    @overload
    async def price_sets(self, **params: Unpack[CourtyardPriceSetsTextResponseParams]) -> str: ...
    @overload
    async def price_sets(self, **params: Unpack[CourtyardPriceSetsDefaultParams]) -> CourtyardPriceSetsResponse: ...
    @overload
    async def recent_pulls(self, **params: Unpack[CourtyardRecentPullsStreamParams]) -> BinaryIO: ...
    @overload
    async def recent_pulls(self, **params: Unpack[CourtyardRecentPullsTextResponseParams]) -> str: ...
    @overload
    async def recent_pulls(self, **params: Unpack[CourtyardRecentPullsDefaultParams]) -> CourtyardRecentPullsResponse: ...
    @overload
    async def user(self, **params: Unpack[CourtyardUserStreamParams]) -> BinaryIO: ...
    @overload
    async def user(self, **params: Unpack[CourtyardUserTextResponseParams]) -> str: ...
    @overload
    async def user(self, **params: Unpack[CourtyardUserDefaultParams]) -> CourtyardUserResponse: ...

CourtyardAssetDefaultParams = TypedDict('CourtyardAssetDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'proof_of_integrity': Required[str],
    'view': NotRequired[Literal['product', 'native']],
}, total=False)

CourtyardAssetTextResponseParams = TypedDict('CourtyardAssetTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'proof_of_integrity': Required[str],
    'view': NotRequired[Literal['product', 'native']],
}, total=False)

CourtyardAssetStreamParams = TypedDict('CourtyardAssetStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'proof_of_integrity': Required[str],
    'view': NotRequired[Literal['product', 'native']],
}, total=False)

CourtyardAssetEstimateDefaultParams = TypedDict('CourtyardAssetEstimateDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'proof_of_integrity': Required[str],
}, total=False)

CourtyardAssetEstimateTextResponseParams = TypedDict('CourtyardAssetEstimateTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'proof_of_integrity': Required[str],
}, total=False)

CourtyardAssetEstimateStreamParams = TypedDict('CourtyardAssetEstimateStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'proof_of_integrity': Required[str],
}, total=False)

CourtyardAssetTransactionsDefaultParams = TypedDict('CourtyardAssetTransactionsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'proof_of_integrity': Required[str],
}, total=False)

CourtyardAssetTransactionsTextResponseParams = TypedDict('CourtyardAssetTransactionsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'proof_of_integrity': Required[str],
}, total=False)

CourtyardAssetTransactionsStreamParams = TypedDict('CourtyardAssetTransactionsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'proof_of_integrity': Required[str],
}, total=False)

CourtyardOwnershipDefaultParams = TypedDict('CourtyardOwnershipDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'owner': Required[str],
    'wallet_type': NotRequired[Literal['internal', 'external', 'both']],
    'offset': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

CourtyardOwnershipTextResponseParams = TypedDict('CourtyardOwnershipTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'owner': Required[str],
    'wallet_type': NotRequired[Literal['internal', 'external', 'both']],
    'offset': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

CourtyardOwnershipStreamParams = TypedDict('CourtyardOwnershipStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'owner': Required[str],
    'wallet_type': NotRequired[Literal['internal', 'external', 'both']],
    'offset': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

CourtyardCollectionAttributesDefaultParams = TypedDict('CourtyardCollectionAttributesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'collection': Required[str],
}, total=False)

CourtyardCollectionAttributesTextResponseParams = TypedDict('CourtyardCollectionAttributesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'collection': Required[str],
}, total=False)

CourtyardCollectionAttributesStreamParams = TypedDict('CourtyardCollectionAttributesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'collection': Required[str],
}, total=False)

CourtyardEventsDefaultParams = TypedDict('CourtyardEventsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

CourtyardEventsTextResponseParams = TypedDict('CourtyardEventsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

CourtyardEventsStreamParams = TypedDict('CourtyardEventsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

CourtyardEventDefaultParams = TypedDict('CourtyardEventDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
}, total=False)

CourtyardEventTextResponseParams = TypedDict('CourtyardEventTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
}, total=False)

CourtyardEventStreamParams = TypedDict('CourtyardEventStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
}, total=False)

CourtyardLeaderboardDefaultParams = TypedDict('CourtyardLeaderboardDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'year': NotRequired[int],
    'month': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

CourtyardLeaderboardTextResponseParams = TypedDict('CourtyardLeaderboardTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'year': NotRequired[int],
    'month': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

CourtyardLeaderboardStreamParams = TypedDict('CourtyardLeaderboardStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'year': NotRequired[int],
    'month': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

CourtyardMarketDefaultParams = TypedDict('CourtyardMarketDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

CourtyardMarketTextResponseParams = TypedDict('CourtyardMarketTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

CourtyardMarketStreamParams = TypedDict('CourtyardMarketStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

CourtyardActivityDefaultParams = TypedDict('CourtyardActivityDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'offset': NotRequired[int],
    'limit': NotRequired[int],
    'tx_type': NotRequired[Literal['sale', 'mint', 'transfer']],
    'user': NotRequired[str],
    'exclude_user': NotRequired[str],
}, total=False)

CourtyardActivityTextResponseParams = TypedDict('CourtyardActivityTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'offset': NotRequired[int],
    'limit': NotRequired[int],
    'tx_type': NotRequired[Literal['sale', 'mint', 'transfer']],
    'user': NotRequired[str],
    'exclude_user': NotRequired[str],
}, total=False)

CourtyardActivityStreamParams = TypedDict('CourtyardActivityStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'offset': NotRequired[int],
    'limit': NotRequired[int],
    'tx_type': NotRequired[Literal['sale', 'mint', 'transfer']],
    'user': NotRequired[str],
    'exclude_user': NotRequired[str],
}, total=False)

CourtyardMarketFacetValuesDefaultParams = TypedDict('CourtyardMarketFacetValuesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'body': Required[CourtyardMarketFacetValuesBody],
}, total=False)

CourtyardMarketFacetValuesTextResponseParams = TypedDict('CourtyardMarketFacetValuesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'body': Required[CourtyardMarketFacetValuesBody],
}, total=False)

CourtyardMarketFacetValuesStreamParams = TypedDict('CourtyardMarketFacetValuesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'body': Required[CourtyardMarketFacetValuesBody],
}, total=False)

CourtyardRecentlyListedDefaultParams = TypedDict('CourtyardRecentlyListedDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'limit': NotRequired[int],
}, total=False)

CourtyardRecentlyListedTextResponseParams = TypedDict('CourtyardRecentlyListedTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'limit': NotRequired[int],
}, total=False)

CourtyardRecentlyListedStreamParams = TypedDict('CourtyardRecentlyListedStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'limit': NotRequired[int],
}, total=False)

CourtyardMarketSearchDefaultParams = TypedDict('CourtyardMarketSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'body': Required[CourtyardMarketSearchBody],
}, total=False)

CourtyardMarketSearchTextResponseParams = TypedDict('CourtyardMarketSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'body': Required[CourtyardMarketSearchBody],
}, total=False)

CourtyardMarketSearchStreamParams = TypedDict('CourtyardMarketSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'body': Required[CourtyardMarketSearchBody],
}, total=False)

CourtyardTransactionDefaultParams = TypedDict('CourtyardTransactionDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'tx_hash': Required[str],
}, total=False)

CourtyardTransactionTextResponseParams = TypedDict('CourtyardTransactionTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'tx_hash': Required[str],
}, total=False)

CourtyardTransactionStreamParams = TypedDict('CourtyardTransactionStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'tx_hash': Required[str],
}, total=False)

CourtyardPacksDefaultParams = TypedDict('CourtyardPacksDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

CourtyardPacksTextResponseParams = TypedDict('CourtyardPacksTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

CourtyardPacksStreamParams = TypedDict('CourtyardPacksStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

CourtyardPackCatalogDefaultParams = TypedDict('CourtyardPackCatalogDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'sort': NotRequired[Literal['pulls24h']],
    'view': NotRequired[Literal['card']],
}, total=False)

CourtyardPackCatalogTextResponseParams = TypedDict('CourtyardPackCatalogTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'sort': NotRequired[Literal['pulls24h']],
    'view': NotRequired[Literal['card']],
}, total=False)

CourtyardPackCatalogStreamParams = TypedDict('CourtyardPackCatalogStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'sort': NotRequired[Literal['pulls24h']],
    'view': NotRequired[Literal['card']],
}, total=False)

CourtyardPackDefaultParams = TypedDict('CourtyardPackDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
    'view': NotRequired[Literal['product', 'native']],
}, total=False)

CourtyardPackTextResponseParams = TypedDict('CourtyardPackTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
    'view': NotRequired[Literal['product', 'native']],
}, total=False)

CourtyardPackStreamParams = TypedDict('CourtyardPackStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
    'view': NotRequired[Literal['product', 'native']],
}, total=False)

CourtyardPackPullsDefaultParams = TypedDict('CourtyardPackPullsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
    'limit': NotRequired[int],
}, total=False)

CourtyardPackPullsTextResponseParams = TypedDict('CourtyardPackPullsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
    'limit': NotRequired[int],
}, total=False)

CourtyardPackPullsStreamParams = TypedDict('CourtyardPackPullsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
    'limit': NotRequired[int],
}, total=False)

CourtyardPackStockDefaultParams = TypedDict('CourtyardPackStockDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
}, total=False)

CourtyardPackStockTextResponseParams = TypedDict('CourtyardPackStockTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
}, total=False)

CourtyardPackStockStreamParams = TypedDict('CourtyardPackStockStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
}, total=False)

CourtyardPriceGuideDefaultParams = TypedDict('CourtyardPriceGuideDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

CourtyardPriceGuideTextResponseParams = TypedDict('CourtyardPriceGuideTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

CourtyardPriceGuideStreamParams = TypedDict('CourtyardPriceGuideStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

CourtyardPriceCardDefaultParams = TypedDict('CourtyardPriceCardDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'category': Required[str],
    'set': Required[str],
    'card': Required[str],
    'grade': NotRequired[str],
}, total=False)

CourtyardPriceCardTextResponseParams = TypedDict('CourtyardPriceCardTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'category': Required[str],
    'set': Required[str],
    'card': Required[str],
    'grade': NotRequired[str],
}, total=False)

CourtyardPriceCardStreamParams = TypedDict('CourtyardPriceCardStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'category': Required[str],
    'set': Required[str],
    'card': Required[str],
    'grade': NotRequired[str],
}, total=False)

CourtyardPriceCategoriesDefaultParams = TypedDict('CourtyardPriceCategoriesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

CourtyardPriceCategoriesTextResponseParams = TypedDict('CourtyardPriceCategoriesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

CourtyardPriceCategoriesStreamParams = TypedDict('CourtyardPriceCategoriesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

CourtyardPriceCategoryDefaultParams = TypedDict('CourtyardPriceCategoryDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'category': Required[str],
    'grader': NotRequired[str],
    'sort': NotRequired[Literal['price_desc', 'price_asc']],
    'page': NotRequired[int],
}, total=False)

CourtyardPriceCategoryTextResponseParams = TypedDict('CourtyardPriceCategoryTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'category': Required[str],
    'grader': NotRequired[str],
    'sort': NotRequired[Literal['price_desc', 'price_asc']],
    'page': NotRequired[int],
}, total=False)

CourtyardPriceCategoryStreamParams = TypedDict('CourtyardPriceCategoryStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'category': Required[str],
    'grader': NotRequired[str],
    'sort': NotRequired[Literal['price_desc', 'price_asc']],
    'page': NotRequired[int],
}, total=False)

CourtyardPriceSearchDefaultParams = TypedDict('CourtyardPriceSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': Required[str],
    'refine': NotRequired[str],
    'category': NotRequired[str],
    'grader': NotRequired[str],
    'sort': NotRequired[Literal['relevance', 'sales_desc', 'price_desc', 'price_asc']],
    'page': NotRequired[int],
}, total=False)

CourtyardPriceSearchTextResponseParams = TypedDict('CourtyardPriceSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': Required[str],
    'refine': NotRequired[str],
    'category': NotRequired[str],
    'grader': NotRequired[str],
    'sort': NotRequired[Literal['relevance', 'sales_desc', 'price_desc', 'price_asc']],
    'page': NotRequired[int],
}, total=False)

CourtyardPriceSearchStreamParams = TypedDict('CourtyardPriceSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': Required[str],
    'refine': NotRequired[str],
    'category': NotRequired[str],
    'grader': NotRequired[str],
    'sort': NotRequired[Literal['relevance', 'sales_desc', 'price_desc', 'price_asc']],
    'page': NotRequired[int],
}, total=False)

CourtyardPriceSetDefaultParams = TypedDict('CourtyardPriceSetDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'category': Required[str],
    'set': Required[str],
    'grader': NotRequired[str],
    'sort': NotRequired[Literal['value', 'traded']],
    'page': NotRequired[int],
}, total=False)

CourtyardPriceSetTextResponseParams = TypedDict('CourtyardPriceSetTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'category': Required[str],
    'set': Required[str],
    'grader': NotRequired[str],
    'sort': NotRequired[Literal['value', 'traded']],
    'page': NotRequired[int],
}, total=False)

CourtyardPriceSetStreamParams = TypedDict('CourtyardPriceSetStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'category': Required[str],
    'set': Required[str],
    'grader': NotRequired[str],
    'sort': NotRequired[Literal['value', 'traded']],
    'page': NotRequired[int],
}, total=False)

CourtyardPriceSetsDefaultParams = TypedDict('CourtyardPriceSetsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'category': Required[str],
    'page': NotRequired[int],
}, total=False)

CourtyardPriceSetsTextResponseParams = TypedDict('CourtyardPriceSetsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'category': Required[str],
    'page': NotRequired[int],
}, total=False)

CourtyardPriceSetsStreamParams = TypedDict('CourtyardPriceSetsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'category': Required[str],
    'page': NotRequired[int],
}, total=False)

CourtyardRecentPullsDefaultParams = TypedDict('CourtyardRecentPullsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'limit': NotRequired[int],
    'image_metadata': NotRequired[Literal['lqip']],
    'vending_machine_ids': NotRequired[list[str]],
}, total=False)

CourtyardRecentPullsTextResponseParams = TypedDict('CourtyardRecentPullsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'limit': NotRequired[int],
    'image_metadata': NotRequired[Literal['lqip']],
    'vending_machine_ids': NotRequired[list[str]],
}, total=False)

CourtyardRecentPullsStreamParams = TypedDict('CourtyardRecentPullsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'limit': NotRequired[int],
    'image_metadata': NotRequired[Literal['lqip']],
    'vending_machine_ids': NotRequired[list[str]],
}, total=False)

CourtyardUserDefaultParams = TypedDict('CourtyardUserDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'user': Required[str],
    'wallet_type': NotRequired[Literal['internal', 'external', 'both']],
    'offset': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

CourtyardUserTextResponseParams = TypedDict('CourtyardUserTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'user': Required[str],
    'wallet_type': NotRequired[Literal['internal', 'external', 'both']],
    'offset': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

CourtyardUserStreamParams = TypedDict('CourtyardUserStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'user': Required[str],
    'wallet_type': NotRequired[Literal['internal', 'external', 'both']],
    'offset': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)
