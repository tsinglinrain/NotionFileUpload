# 思路

在一个database中设置为主网盘管理界面,所有附件组成,所有附件只存在database的property之中.

然后用这个上传进行上传管理

用列举进行列举管理.

上传成功后就可以获取id

简单而言,通过id附加到对外分享的数据库就可以永久访问,隐私性差,或者单独创建一个数据库作为分享.

尽自己访问,就要设置token,然后时间为一个小时,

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


首先需要确定范式

可以从常用需求上考虑

比如黑镜作为一个界面, 然后files存储黑镜的每一集.



# 链接上传图片测试

```bash
https://cn.bing.com/th?id=OHR.MonaValePool_ZH-CN7968271596_UHD.jpg
```

You have an existing CDN or media server
You have stable, permanent URLs
Your files are publicly accessible and don’t require authentication
You don’t want to upload files into Notion

看来还是不行.

但我还没试过, 可行的.

```bash
https://cassette.sphdigital.com.sg/image/zaobao/046d62f417bdaf388061fe7212aacccb26beea3819584347a141ba2b1e481b2f
```

```bash
https://fanjiao-media.fanjiao.co/FoXrhlrnTtn4cQVF9NH2cTtROFoO?imageMogr2/crop/!1075.8370370370371x1438a0a0/format/png/thumbnail/400x
```


将`main.py`再次修改,修改成专门生成`id`的样子.


不支持中文,what?