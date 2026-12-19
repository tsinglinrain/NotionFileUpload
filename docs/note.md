# 思路

在一个database中设置为主网盘管理界面,所有附件组成,所有附件只存储在database的property之中.

然后用这个上传进行上传管理

用列举进行列举管理.

上传成功后就可以获取id

简单而言, 通过id附加到对外分享的数据库就可以永久访问, 隐私性差, 或者单独创建一个数据库作为分享.

仅自己访问, 就要设置token, 然后时间为一个小时,

> Downloading an uploaded file
> 
> Attaching a file upload gives you access to a temporary download URL via the Notion API.
> 
> 
> These URLs expire after 1 hour.
> 
> 
> To refresh access, re-fetch the page, block, or database where the file is attached.
> 
> 
> 
> 📌 Tip: A file becomes persistent and reusable after the first successful attachment — no need to re-upload.

也就是说必须访问界面获取链接才可以.


首先需要确定**范式**

可以从常用**需求**上考虑

比如黑镜作为一个界面, 然后files存储黑镜的每一集.

暂时没想好.

另外不希望被滥用, 这个内容我看简悦也是说不希望滥用, 我觉得他们肯定已经写出来了


# 链接上传图片测试

```bash
https://cn.bing.com/th?id=OHR.MonaValePool_ZH-CN7968271596_UHD.jpg
```

You have an existing CDN or media server
You have stable, permanent URLs
Your files are publicly accessible and don’t require authentication
You don’t want to upload files into Notion


```bash
https://cassette.sphdigital.com.sg/image/zaobao/046d62f417bdaf388061fe7212aacccb26beea3819584347a141ba2b1e481b2f
```

```bash
https://fanjiao-media.fanjiao.co/FoXrhlrnTtn4cQVF9NH2cTtROFoO?imageMogr2/crop/!1075.8370370370371x1438a0a0/format/png/thumbnail/400x
```

# 创建数据库

在指定的父页面中创建一个数据库作为子页面，并带有指定的属性架构。目前，新数据库的父级必须是一个 Notion 页面或一个 wiki 数据库

# 代码规范化

看了几个代码, 完全没有注释, 阅读起来很困难

代码一定要规范化, 想要展示给他人看的代码, 一定要有一个代码思路.


完全照搬非常不合理, 官方也没有做到很大程度的封装.

create a file upload这一部分, 包含了external_file, 但是这一部分直接上传即可, 只需要等待轮询结束即可, 根本就不需要后续的上传.

也可以看到, 官方send a file upload这一部分也没有函数封装

Complete a file upload也是没有封装

建议用Google的试一试

所以自己在做的时候就可以自行封装, 还是个研究思路的问题.

心有所想,事有所成
